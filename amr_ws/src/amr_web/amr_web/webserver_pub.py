#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist, PoseStamped
from std_msgs.msg import String
from sensor_msgs.msg import Image
import threading
import json
import base64
from http.server import BaseHTTPRequestHandler, HTTPServer
import cv2
from cv_bridge import CvBridge
import socket
import os

# Global variables to store the latest data
latest_odom = {'position': {'x': 0.0, 'y': 0.0, 'z': 0.0}, 'orientation': {'x': 0.0, 'y': 0.0, 'z': 0.0, 'w': 1.0}}
latest_camera_frame = ""

class RobotNode(Node):
    def __init__(self):
        super().__init__('robot_control_node')
        
        # Define QoS profile with "best effort" reliability
        best_effort_qos = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10
        )
        
        # Create subscriber for odometry with best effort QoS
        self.subscription_odom = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            qos_profile=best_effort_qos)
            
        # Create subscriber for camera with best effort QoS
        self.subscription_camera = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.camera_callback,
            qos_profile=best_effort_qos)
            
        # Create publisher for velocity commands
        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10)
            
        # Create publisher for place commands with reliable QoS
        reliable_qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.TRANSIENT_LOCAL,
            depth=10
        )
        self.place_publisher = self.create_publisher(
            String,
            '/place',
            reliable_qos)
            
        # Define waypoints dictionary - UPDATED with new locations
        self.waypoints = {
            "industrial": {"name": "Industrial Robotics", "x": 1.0, "y": 0.0, "z": 0.0},
            "mobile": {"name": "Mobile Robotics", "x": 0.0, "y": 1.0, "z": 0.0},
            "iot": {"name": "IOT", "x": -1.0, "y": 0.0, "z": 0.0},
            "admission": {"name": "Admission Office", "x": 0.0, "y": -1.0, "z": 0.0},
            "check": {"name": "check ", "x": 1.5, "y": 1.5, "z": 0.0},
            "drone": {"name": "Drone Lab", "x": -1.5, "y": 1.5, "z": 0.0},
            "printing": {"name": "3D Printing", "x": -1.5, "y": -1.5, "z": 0.0},
            "arvr": {"name": "AR/VR", "x": 1.5, "y": -1.5, "z": 0.0},
            "pcb": {"name": "PCB", "x": 2.0, "y": 0.0, "z": 0.0},
            "embedded": {"name": "Embedded Systems", "x": 0.0, "y": 2.0, "z": 0.0},
            "service": {"name": "Service Room", "x": -2.0, "y": 0.0, "z": 0.0}
        }
            
        # CV bridge for converting ROS images to OpenCV format
        self.cv_bridge = CvBridge()
            
        self.get_logger().info('Node started: listening to /odom and /camera/image_raw, publishing to /cmd_vel and /place')
        
    def get_waypoint(self, waypoint_id):
        """Returns the coordinates for the specified waypoint ID"""
        if waypoint_id in self.waypoints:
            return self.waypoints[waypoint_id]
        else:
            self.get_logger().error(f"Unknown waypoint ID: {waypoint_id}")
            return None
            
    def publish_place_command(self, place_id):
        """Publishes place name to the /place topic with reliable QoS"""
        try:
            if place_id in self.waypoints:
                # Publish the place ID as a string
                place_msg = String()
                place_msg.data = place_id
                
                # Publish only once
                self.place_publisher.publish(place_msg)
                self.get_logger().info(f"Published place ID: {place_id} to /place topic")
                
                return True
            else:
                self.get_logger().error(f"Unknown place ID: {place_id}")
                return False
        except Exception as e:
            self.get_logger().error(f"Error publishing place command: {str(e)}")
            return False
    
    def publish_stop_command(self):
        """Publishes a stop command to the cmd_vel topic to stop the robot"""
        try:
            # Create a zero velocity command
            stop_msg = Twist()
            stop_msg.linear.x = 0.0
            stop_msg.linear.y = 0.0
            stop_msg.linear.z = 0.0
            stop_msg.angular.x = 0.0
            stop_msg.angular.y = 0.0
            stop_msg.angular.z = 0.0
            
            # Publish the stop command
            self.publisher.publish(stop_msg)
            self.get_logger().info("Emergency stop command sent")
            
            return True
        except Exception as e:
            self.get_logger().error(f"Error publishing stop command: {str(e)}")
            return False

    def odom_callback(self, msg):
        global latest_odom
        # Extract only position and orientation data
        latest_odom = {
            'position': {
                'x': round(msg.pose.pose.position.x, 3),
                'y': round(msg.pose.pose.position.y, 3),
                'z': round(msg.pose.pose.position.z, 3)
            },
            'orientation': {
                'x': round(msg.pose.pose.orientation.x, 3),
                'y': round(msg.pose.pose.orientation.y, 3),
                'z': round(msg.pose.pose.orientation.z, 3),
                'w': round(msg.pose.pose.orientation.w, 3)
            }
        }
        
    def camera_callback(self, msg):
        global latest_camera_frame
        try:
            # Convert ROS Image message to OpenCV image
            cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Resize image if needed (optional)
            # cv_image = cv2.resize(cv_image, (640, 480))
            
            # Convert OpenCV image to JPEG
            _, jpeg_image = cv2.imencode('.jpg', cv_image, [cv2.IMWRITE_JPEG_QUALITY, 70])
            
            # Convert JPEG to base64 string for embedding in HTML
            latest_camera_frame = base64.b64encode(jpeg_image).decode('utf-8')
        except Exception as e:
            self.get_logger().error(f'Error processing camera frame: {str(e)}')
        
    def publish_velocity(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = float(linear_x)
        msg.angular.z = float(angular_z)
        self.publisher.publish(msg)
        self.get_logger().info(f'Published cmd_vel: linear.x={linear_x}, angular.z={angular_z}')

class WebServerHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global latest_odom, latest_camera_frame
        
        if self.path.startswith('/cmd_vel'):
            # Parse command from URL parameters
            import urllib.parse
            params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            linear_x = float(params.get('linear_x', ['0'])[0])
            angular_z = float(params.get('angular_z', ['0'])[0])
            
            # Access the ROS2 node and publish velocity
            ros_node = self.server.ros_node
            ros_node.publish_velocity(linear_x, angular_z)
            
            # Send a simple response
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(f"Command sent: linear_x={linear_x}, angular_z={angular_z}".encode('utf-8'))
            return
        
        elif self.path == '/stop':
            # Handle emergency stop requests
            ros_node = self.server.ros_node
            result = ros_node.publish_stop_command()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response_data = {
                "status": "success",
                "message": "Emergency stop command sent"
            }
            self.wfile.write(json.dumps(response_data).encode('utf-8'))
            return
            
        elif self.path.startswith('/navigate/'):
            # Handle waypoint navigation requests
            place_id = self.path.split('/')[-1]  # Extract place ID from URL
            
            # Access the ROS2 node
            ros_node = self.server.ros_node
            
            # Get waypoint data from the ROS node
            waypoint_data = ros_node.get_waypoint(place_id)
            
            # Print explicit debugging
            print(f"Place navigation requested: {place_id}")
            print(f"Waypoint data: {waypoint_data}")
            
            if waypoint_data:
                # Publish the place command
                result = ros_node.publish_place_command(place_id)
                print(f"Publish result: {result}")
                
                # Log the waypoint request
                self.log_message("Place command published: %s - %s", place_id, str(waypoint_data['name']))
                
                # Send the waypoint data as response
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response_data = {
                    "status": "success",
                    "message": f"Navigating to {waypoint_data['name']}",
                    "waypoint": waypoint_data
                }
                self.wfile.write(json.dumps(response_data).encode('utf-8'))
            else:
                # Send error response
                self.send_response(404)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                error_data = {
                    "status": "error", 
                    "message": f"Unknown place: {place_id}"
                }
                self.wfile.write(json.dumps(error_data).encode('utf-8'))
            return
            
        elif self.path == '/camera_feed':
            # Return just the camera data for AJAX updates
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            if latest_camera_frame:
                self.wfile.write(latest_camera_frame.encode('utf-8'))
            else:
                self.wfile.write("No camera data available".encode('utf-8'))
            return
            
        elif self.path == '/odom_data':
            # Return just the odom data for AJAX updates
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(latest_odom).encode('utf-8'))
            return
            
        # Default path: serve the HTML interface
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        # Basic HTML without f-string templating for JavaScript
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>ROS2 Robot Control</title>
            <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
            <style>
                * { box-sizing: border-box; }
                body { 
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                    margin: 0; 
                    padding: 0; 
                    background-color: #f0f5ff;
                    color: #333; 
                }
                .header { 
                    background-color: #2c3e50; 
                    color: white; 
                    padding: 15px 20px; 
                    text-align: center; 
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1); 
                }
                .header h1 { 
                    margin: 0; 
                    font-size: 24px; 
                }
                .dashboard { 
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    grid-template-rows: auto 1fr;
                    grid-template-areas: 
                        "odom camera"
                        "controls camera";
                    gap: 20px;
                    padding: 20px;
                    height: calc(100vh - 60px);
                }
                .panel { 
                    background-color: white; 
                    border-radius: 8px; 
                    box-shadow: 0 6px 12px rgba(0,0,0,0.1); 
                    overflow: hidden;
                    transition: all 0.3s ease;
                }
                .panel:hover { 
                    box-shadow: 0 8px 16px rgba(0,0,0,0.2); 
                }
                .panel-header { 
                    background-color: #3498db; 
                    color: white; 
                    padding: 12px 15px; 
                    font-size: 16px; 
                    font-weight: bold; 
                }
                .panel-content { 
                    padding: 15px; 
                }
                .odom-panel { grid-area: odom; }
                .camera-panel { grid-area: camera; height: 100%; }
                .control-panel { grid-area: controls; }
                
                #camera-feed { 
                    width: 100%; 
                    height: calc(100% - 50px); 
                    object-fit: cover;
                    background-color: #000; 
                    display: block;
                }
                
                pre { 
                    background-color: #f8f9fa; 
                    padding: 10px; 
                    border-radius: 4px; 
                    overflow: auto;
                    font-family: monospace;
                    font-size: 14px;
                    margin: 0;
                }
                
                .waypoints-container { 
                    padding: 15px;
                    height: calc(100% - 50px);
                    overflow-y: auto;
                }
                
                .waypoints-grid { 
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    grid-gap: 10px;
                }
                
                .waypoint-btn { 
                    background-color: #27ae60;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 15px;
                    cursor: pointer;
                    font-weight: bold;
                    transition: all 0.2s;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    flex-direction: column;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    margin-bottom: 10px;
                }
                
                .waypoint-btn:hover { 
                    background-color: #2ecc71;
                    transform: translateY(-2px);
                    box-shadow: 0 6px 8px rgba(0,0,0,0.15);
                }
                
                .waypoint-btn i { 
                    font-size: 24px;
                    margin-bottom: 8px;
                }
                
                #status { 
                    margin-top: 15px;
                    background-color: #f8f9fa;
                    padding: 8px;
                    border-radius: 4px;
                    font-family: monospace;
                }
                
                .notification {
                    position: fixed;
                    top: 20px;
                    right: 20px;
                    padding: 15px;
                    border-radius: 5px;
                    color: white;
                    font-weight: bold;
                    z-index: 1000;
                    transform: translateX(100%);
                    transition: transform 0.3s ease-in-out;
                }
                
                .notification.success {
                    background-color: #2ecc71;
                }
                
                .notification.error {
                    background-color: #e74c3c;
                }
                
                .notification.show {
                    transform: translateX(0);
                }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>ROS2 Robot Navigation Dashboard</h1>
            </div>
            
            <div class="dashboard">
                <!-- Odometry panel - top left -->
                <div class="panel odom-panel">
                    <div class="panel-header">
                        <i class="fas fa-location-dot"></i> Odometry Data
                    </div>
                    <div class="panel-content">
                        <pre id="odom-data"></pre>
                    </div>
                </div>
                
                <!-- Camera panel - right side -->
                <div class="panel camera-panel">
                    <div class="panel-header">
                        <i class="fas fa-video"></i> Camera Feed
                    </div>
                    <img id="camera-feed" alt="Camera feed not available">
                </div>
                
                <!-- Controls panel - bottom left -->
                <div class="panel control-panel">
                    <div class="panel-header">
                        <i class="fas fa-map-marker-alt"></i> Navigation Waypoints
                    </div>
                    <div class="waypoints-container">
                        <div id="status">Select a destination to navigate</div>
                        <div class="waypoints-grid">
                            <!-- 10 Waypoint buttons -->
                            <button class="waypoint-btn" data-place="industrial">
                                <i class="fas fa-robot"></i>
                                Industrial Robotics
                            </button>
                            <button class="waypoint-btn" data-place="mobile">
                                <i class="fas fa-truck-monster"></i>
                                Mobile Robotics
                            </button>
                            <button class="waypoint-btn" data-place="iot">
                                <i class="fas fa-network-wired"></i>
                                IOT
                            </button>
                            <button class="waypoint-btn" data-place="admission">
                                <i class="fas fa-door-open"></i>
                                Admission Office
                            </button>
                            <button class="waypoint-btn" data-place="check">
                                <i class="fas fa-plane"></i>
                                check Training
                            </button>
                            <button class="waypoint-btn" data-place="drone">
                                <i class="fas fa-helicopter"></i>
                                Drone Lab
                            </button>
                            <button class="waypoint-btn" data-place="printing">
                                <i class="fas fa-print"></i>
                                3D Printing
                            </button>
                            <button class="waypoint-btn" data-place="arvr">
                                <i class="fas fa-vr-cardboard"></i>
                                AR/VR
                            </button>
                            <button class="waypoint-btn" data-place="pcb">
                                <i class="fas fa-microchip"></i>
                                PCB
                            </button>
                            <button class="waypoint-btn" data-place="embedded">
                                <i class="fas fa-memory"></i>
                                Embedded Systems
                            </button>
                            <button class="waypoint-btn" data-place="service">
                                <i class="fas fa-tools"></i>
                                Service Room
                            </button>
                        </div>
                    </div>
                </div>
            </div>
            
            <div id="notification" class="notification">
                Notification message
            </div>
            
            <script>
                // Function to update camera feed
                function updateCameraFeed() {
                    fetch("/camera_feed")
                        .then(response => response.text())
                        .then(data => {
                            if (data && data.length > 100) {
                                document.getElementById("camera-feed").src = "data:image/jpeg;base64," + data;
                            }
                        })
                        .catch(error => console.error("Error updating camera feed:", error));
                    
                    setTimeout(updateCameraFeed, 100);
                }
                
                // Function to update odometry data
                function updateOdomData() {
                    fetch("/odom_data")
                        .then(response => response.json())
                        .then(data => {
                            document.getElementById("odom-data").textContent = JSON.stringify(data, null, 2);
                        })
                        .catch(error => console.error("Error updating odometry data:", error));
                    
                    setTimeout(updateOdomData, 500);
                }
                
                // Start updating data
                updateCameraFeed();
                updateOdomData();
                
                // Function to show notification
                function showNotification(message, type = "success") {
                    const notification = document.getElementById("notification");
                    notification.textContent = message;
                    notification.className = "notification " + type;
                    notification.classList.add("show");
                    
                    setTimeout(() => {
                        notification.classList.remove("show");
                    }, 3000);
                }
                
                // Function to navigate to a place
                function navigateToPlace(placeId) {
                    fetch("/navigate/" + placeId)
                        .then(response => response.json())
                        .then(data => {
                            if (data.status === "success") {
                                document.getElementById("status").innerHTML = `<strong>${data.message}</strong>`;
                                showNotification(data.message);
                                console.log(`Navigation to ${placeId} initiated`);
                            } else {
                                document.getElementById("status").innerHTML = `<strong>Error: ${data.message}</strong>`;
                                showNotification(data.message, "error");
                                console.error(`Navigation error: ${data.message}`);
                            }
                        })
                        .catch(error => {
                            console.error("Error navigating to place:", error);
                            document.getElementById("status").innerHTML = "<strong>Error: Failed to send navigation command</strong>";
                            showNotification("Failed to send navigation command", "error");
                        });
                }
                
                // Waypoint buttons event listeners
                document.querySelectorAll('.waypoint-btn').forEach(button => {
                    button.addEventListener('click', function() {
                        const placeId = this.getAttribute('data-place');
                        navigateToPlace(placeId);
                    });
                });
            </script>
        </body>
        </html>
        """
        
        self.wfile.write(html.encode('utf-8'))

def run_webserver(ros_node, server_class=HTTPServer, handler_class=WebServerHandler, port=8080):
    server_address = ('', port)
    
    # Suppress standard HTTP server logs
    class QuietHandler(handler_class):
        def log_message(self, format, *args):
            # Only log waypoint navigation or errors
            if "waypoint" in str(args) or "place" in str(args) or (len(args) > 1 and args[1] != '200'):
                super().log_message(format, *args)
    
    # Try to start server, if port is busy, increment and try again
    max_attempts = 10
    for attempt in range(max_attempts):
        try:
            httpd = server_class(server_address, QuietHandler)
            httpd.ros_node = ros_node
            actual_port = port + attempt
            print(f'Starting web server on port {actual_port}...')
            print(f'Open http://localhost:{actual_port} in your browser')
            httpd.serve_forever()
            break
        except OSError as e:
            if e.errno == 98:  # Address already in use
                print(f"Port {port + attempt} is busy, trying port {port + attempt + 1}")
                server_address = ('', port + attempt + 1)
            else:
                raise
    else:
        print(f"Failed to find an available port after {max_attempts} attempts")
        raise RuntimeError("No available ports found")

def main():
    # Initialize ROS2
    rclpy.init()
    
    # Create the node
    ros_node = RobotNode()
    
    # Start the web server in a separate thread
    webserver_thread = threading.Thread(target=run_webserver, args=(ros_node,))
    webserver_thread.daemon = True
    webserver_thread.start()
    
    print('ROS2 Robot Control Web Server is running.')
    
    try:
        # Spin the ROS2 node
        rclpy.spin(ros_node)
    except KeyboardInterrupt:
        print('Interrupted')
    finally:
        # Cleanup
        ros_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()