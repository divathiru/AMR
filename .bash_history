sudo apt install python3-flask
sudo apt update
sudo apt install python3-flask
pip install flask opencv-python
sudo apt install python3-opencv
clear
python3 testing.py 
locale  # check for UTF-8
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
locale  # verify settings
sudo apt install software-properties-common
sudo add-apt-repository universe
sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
sudo apt update
sudo apt upgrade
sudo apt install ros-humble-ros-base
source /opt/ros/humble/setup.bash
clear
sudo apt update
sudo apt install ffmpeg
clear
ffmpeg -f video4linux2 -i /dev/video0 -frames:v 1 output.jpg
clear
ffmpeg -f video4linux2 -s 1280x720 -i /dev/video0 -frames:v 1 output.jpg
ls /dev/video
ls /dev/video*
clear
python3 testing.py 
sudo raspi-config
clear
sudo raspi-config
clear
python3 testing.py 
ffmpeg -f video4linux2 -i /dev/video0 -frames:v 1 test.jpg
clear
lear
clear
python3 testing.py 
v4l2-ctl --list-devices
sudo apt intall v4l2-util
sudo apt install v4l-utils
clear
sudo reboot
sudo nano /boot/firmware/config.txt 
sudo reboot
python3 testing.py 
[A
python3 testing.py 
source /opt/ros/humble/setup.bash 
ros2 run v4l2_camera v4l2_camera_node
clear
cd kkr/
cd src/
ls
ros2 pkg create
clear
sudo nano ~/.bashrc
source ~/.bashrc
clear
ros2 pkg create amr_camera --build-type ament_python--license "Apache-2.0"
ros2 pkg create amr_camera --build-type ament_python --license "Apache-2.0"
clear
cd..
cd ..
c
b
s
ros2 run amr_camera amr_camera_node 
clear
sudo apt install ros-humble-cv-bridge
pip install numpy
sudo apt install ros-humble-cv-bridge
ros2 run amr_camera amr_camera_node 
clear
c
b
s
ros2 run amr_camera amr_camera_node 
clear
sudo nano /boot/firmware/config.txt 
sudo reboot
k
cd kkr/
s
ros2 run amr_camera pub 
ros2 run amr_camera amr_camera_node 
cd 
python3 testing.py 
clear
python3 speak_text.py 
pip install gtts pygame
python3 speak_text.py 
sudo nano /boot/firmware/config.txt 
sudo reboot
python3 speak_text.py 
python3 cam_test.py 
sudo nano /boot/firmware/config.txt 
python3 speak_text.py 
sudo apt-get update
sudo apt-get install python3-pip python3-pygame alsa-utils
pip3 install gTTS pygame
clear
python3 speak_text.py 
amixer sset PCM 100%
clear
amixer sset PCM 100%
python3 speak_text.py 
aplay -l
amixer controls
sudo nano /boot/firmware/config.txt 
exit
sudo reboot
ros2 run amr_camera amr_camera_node 
clear
python3 speak_text.py 
ros2 run amr_camera amr_camera_node 
cd amr_ws/src/YDLidar-SDK/
mkdir build
cd build/
cmake ..
make
sudo make install
cd ..
c
b
s
clear
ros2 launch amr_bringup robot.launch.py 
sudo apt install ros-humble-joint-state-publisher
ros2 launch amr_bringup robot.launch.py 
ros2 run amr_camera amr_camera_node 
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_slam slam.launch.py 
ros2 launch amr_navigation amr_navigation.launch.py 
sudo apt install ros-humble-nav2-bringup 
ros2 launch amr_navigation amr_navigation.launch.py 
clear
sudo apt install ros-humble-nav2-amcl
ros2 launch amr_slam slam_am
cd amr_ws/
c
b
clear
s
ros2 launch amr_bringup robot.launch.py 
clear
c
b
s
ros2 launch amr_bringup robot.launch.py 
exit
ros2 launch amr_slam save_map.launch.py 
ros2 launch amr_slam slam.launch.py 
cd testing/
python3 speak_text.py 
alsamixer
python3 speak_text.py 
sudo alsactl store
alsamixer
python3 speak_text.py 
cd
clear
cd kkr/
ls
cd src/
ls
clear
rm -r amr_camera/
ros2 pkg create imu --build-type ament_python
cd ..
c
b
s
ros2 run imu imu_node 
sudo pip3 install smbus2
ros2 run imu imu_node 
cd 
cd amr_ws/
c
b
c
b
s
clear
ros2 launch amr_bringup robot.launch.py 
ros2 run amr_bringup lsm6ds0_node 
c
b
s
ros2 run amr_bringup lsm6ds0_node 
c
b
s
ros2 run amr_bringup lsm6ds0_node 
ros2 launch amr_bringup robot.launch.py 
c
b
s
ros2 launch amr_bringup robot.launch.py 
c
b
s
ros2 launch amr_bringup robot.launch.py 
b
s
ros2 launch amr_bringup robot.launch.py 
b
s
ros2 launch amr_bringup robot.launch.py 
sudo apt install ros-humble-robot-localization
ros2 launch amr_bringup robot.launch.py 
clear
c
b
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr: ./arduino_code/enco/enco.ino
arduino-cli compile --fqbn arduino:avr:uno /arduino_code/enco
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyusb0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ros2 launch amr_bringup robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ros2 launch amr_bringup robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ros2 launch amr_bringup robot.launch.py 
clear
cd /opt/ros/humble/share/nav2_amcl/
ls
cd environment/
ls
cd ..
ls
cd cmake/
ls
cd ..
clear
cd
cd amr
cd amr_ws/
c
s
b
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
cd
cd testing/
python3 speak_text.py 
ros2 run amr_navigation voice 
c
b
c
cd amr_ws/
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
c
b
s
ros2 run amr_navigation voice 
clear
ros2 run amr_navigation voice 
ros2 topic pub --once /place std_msgs/msg/String "data: 'point1'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'point2'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'point3'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'drone'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'point1'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'drone'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'home'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'robotics'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'home'"
ros2 topic pub --once /place std_msgs/msg/String "data: 'robotics'"
c
b
c
clear
ros2 run amr_navigation patrol_bot 
ros2 run amr_navigation patrol_bot  drone
ros2 run amr_navigation patrol_bot  robotics
ros2 run amr_navigation patrol_bot  drone
clear
ros2 run amr_navigation waypoint_follower 
cd amr_ws/
c
b
s
ros2 run amr_web webserver_pub 
ros2 run amr_navigation publish_place robotics
ros2 run amr_navigation publish_place drone
ros2 launch amr_bringup bringup.launch.py 
ros2 launch amr_bringup teleop.launch.py 
sudo apt install ros-humble-teleop-twist-joy
cd amr_ws/
c
b
s
ros2 launch amr_bringup bringup.launch.py 
ros2 launch amr_slam slam.launch.py 
clear
ros2 launch amr_slam slam.launch.py 
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_bringup teleop.launch.py 
clear
ros2 launch amr_bringup teleop.launch.py 
clear
ros2 launch amr_slam slam.launch.py 
clear
ros2 launch amr_slam slam.launch.py 
clear
c;ear
clear
ros2 launch amr_bringup robot.launch.py 
clear
cd amr_ws/
c
b
clear
s
ros2 launch amr_bringup bringup.launch.py 
c
b
ros2 launch amr_slam slam.launch.py
ros2 launch amr_bringup teleop.launch.py 
cd amr_ws/
c
b
s
ros2 launch amr_bringup bringup.launch.py 
c
b
clera
clear
s
clera
clear
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_slam slam.launch.py
                                 ros2 launch amr_bringup teleop.launch.py 
cd amr_ws/
c
b
ros2 launch amr_bringup robot.launch.py 
s
ros2 launch amr_bringup robot.launch.py 
clear
c
b
s
ros2 launch amr_bringup bringup.launch.py map:=map_1
clear
ros2 launch amr_bringup robot.launch.py 
c
b
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
cd amr_ws/
c
b
s
ros2 launch amr_bringup bringup.launch.py 
ros2 launch amr_bringup bringup.launch.py
clear
ros2 launch amr_bringup bringup.launch.py
cd testing/ 
python3 speak_text.py 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ros2 launch amr_bringup bringup.launch.py
clear
ros2 launch amr_bringup bringup.launch.py
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ros2 launch amr_bringup bringup.launch.py
clear
cd amr_ws/
c
b
s
ros2 launch amr_bringup bringup.launch.py
cd amr_ws
rm -rf build install log
colcon build
source install/setup.bash
ros2 launch amr_bringup bringup.launch.py
cd
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
pip install transforms3d
clear
s
ros2 launch bumperbot_localization local_localization.launch.py 
clear
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
mkdir lib
cd 
cd lib/
git clone https://github.com/br3ttb/Arduino-PID-Library.git
cd
cd ~/Arduino/libraries
mkidr ~/Arduino/libraries
mkidr -p  ~/Arduino/libraries
mkdir  ~/Arduino/libraries
mkdir ~/Arduino/libraries
mkdir -p ~/Arduino/libraries
cd Arduino/libraries/
claer
clear
cd
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
clear
cd kkr/
mkdir src
colcon build
clear
rm -r build/ install/ log/
colcon build
sudo apt install ros-$ROS_DISTRO-hardware-interface
clear
rm -r build/ install/ log/
colcon build
sudo apt-get update
sudo apt-get install libserial-dev
clear
rm -r  build/ install/ log/
colcon build
colcon build --packages-select bumperbot_firmware
colcon build --packages-select bumperbot_controller
colcon build --packages-select bumperbot_localization
clear
source install/setup.bash 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
sudo apt install ros-humble-controller-manager
sudo apt install ros-humble-controller-manager\
ros2 launch bumperbot_bringup real_robot.launch.py 
sudo apt install ros-humble-joy-teleop
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
sudo apt install ros-humble-joint-state-broadcaster
sudo apt install ros-humble-diff-drive-controller
sudo apt install ros-humble-ros2-control
sudo apt install ros-humble-ros2-controllers
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
cd 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
colcon build --packages-select bumperbot_description
ls
cd kkr/
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py 
pip install tf-transformations
'clera
clear
pip install tf-transformations
pip install transforms3d
amr@raspberrypi:~/kkr$ pip install tf-transformations
Defaulting to user installation because normal site-packages is not writeable
ERROR: Could not find a version that satisfies the requirement tf-transformations (from versions: none)
ERROR: No matching distribution found for tf-transformations
amr@raspberrypi:~/kkr$ pip install tf-transformations
Defaulting to user installation because normal site-packages is not writeable
ERROR: Could not find a version that satisfies the requirement tf-transformations (from versions: none)
ERROR: No matching distribution found for tf-transformations
amr@raspberrypi:~/kkr$ pip install transforms3d
Defaulting to user installation because normal site-packages is not writeable
Requirement already satisfied: transforms3d in /home/amr/.local/lib/python3.10/site-packages (0.4.2)
Requirement already satisfied: numpy>=1.15 in /usr/lib/python3/dist-packages (from transforms3d) (1.21.5)
amr@raspberrypi:~/kkr$ 
clera
clear
sudo apt-get install ros-humble-tf-transformations
clear
source install/setup.bash 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
colcon build --packages-select bumperbo_controller
colcon build --packages-select bumperb_controller
colcon build --packages-select bumperbot_controller
clear
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py -
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
colcon build --packages-select bumperbot_controller
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
rm -r build/ install/ log/
colcon build
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py 
pip install smbus2
clera
clear
colcon build --packages-select bumperbot_firmware
clear
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py 
sudo apt-get update
sudo apt-get install python3-smbus
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
i2cdetect -y 1
clear
colcon build --packages-select bumperbot_firmware
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
i2cdetect -y 1
clear
colcon build --packages-select bumperbot_firmware
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
s
ros2 param set /controller_manager/bumperbot_controller wheel_radius 0.05
ros2 param set /controller_manager/bumperbot_controller wheel_separation 0.38
find ~/kkr -name "*.yaml" | grep -i hardware
cd kkr/
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
rm -r build/ install/ log/
colcon build
s
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
rm -r build/ install/ log/
colcon build
cllear
clear
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 log level set controller_manager debug
find ~/kkr -name "noisy_controller.py"
clear
colcon build --packages-select bumperbot_controller
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
s
cd 
cd /opt/ros/humble/share/teleop_twist_joy/
ls
cd launch/
ls
code teleop-launch.py 
cd ..
ls
cd config/n
ls
cd config/
ls
code xbox.config.yaml 
clear
ros2 launch amr_bringup teleop.launch.py 
clear
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_slam slam.launch.py 
clear
ros2 launch amr_slam slam.launch.py 
cd kkr/
c
b
source install/setup.bash 
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
colcon build --packages-select bumperbot_controller
s
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
cd
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
clear
ros2 launch bumperbot_bringup real_robot.launch.py 
clear
cd kkr/
c
cd 
ros2 launch amr_bringup robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
clear
ros2 launch amr_bringup robot.launch.py 
cd kkr/
s
b
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
cllear
clear
cd 
ros2 launch amr_bringup robot.launch.py 
ros2 run amr_navigation yaml_waypoint_follower 
ros2 launch amr_slam save_map.launch.py 
clear
cd amr_ws/
c
b
s
colcon build --packages-select amr_navigation 
s
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_bringup bringup.launch.py 
cler
clear
ros2 launch amr_bringup bringup.launch.py 
clear
c
b
s
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
cleaer
clear
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
ros2 launch amr_bringup teleop.launch.py 
cler
clear
ros2 launch amr_bringup teleop.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
clear
cd amr_ws/
c
b
s
ros2 run amr_bringup run 
colcon build --packages-select amr_bringup
s
ros2 run amr_bringup run 
clear
ros2 run amr_bringup run 
clear
colcon build --packages-select amr_bringup
s
cd
cd testing/
python3 cam_test.py 
cd testing/
python3 cam_test.py 
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
cd amr_ws/
c
s
ls
b
s
ros2 run amr_bringup run 
clear
ros2 launch amr_navigation amr_navigation.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
c
clear
b
CLER
clear
s
ros2 launch amr_bringup bringup.launch.py 
s
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
s
ros2 launch amr_bringup bringup.launch.py 
clear
s
ros2 launch amr_bringup bringup.launch.py 
colcon build --packages-select amr_bringup
s
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 run amr_bringup run 
cd testing/
python3 speak_text.py 
ros2 run amr_bringup run 
ifconfig
sudo apt install net-tools
ros2 launch amr_bringup bringup.launch.py 
ros2 launch amr_bringup teleop.launch.py 
clear
cd amr_ws/
s
ros2 launch amr_bringup robot.launch.py 
clear
ls /dev/ttyUSB
ls /dev/ttyUSB *
ls /dev/ttyUSB **
ls /dev/ttyUSB*
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
cd
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
clear
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
ls /dev/ttyUSB0 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 115200
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 115200
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 115200
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 9600
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/simple_encoder_reader/simple_encoder_reader.ino 
screen /dev/ttyUSB0 9600
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
screen /dev/ttyUSB0 9600
ros2 launch amr_bringup teleop.launch.py 
clear
cler
clear
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./ticks/ticks.ino 
clear
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./ticks/ticks.ino 
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encopid/simple_encoder_reader.ino 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino 
screen /dev/ttyUSB0 9600
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
clear
screen /dev/ttyUSB0 9600
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_slam slam.launch.py 
clear
ros2 launch amr_navigation amr_navigation.launch.py 
s
cd amr_ws/
s
ros2 launch amr_navigation amr_navigation.launch.py 
clear
ros2 launch amr_navigation amr_navigation.launch.py 
clear
ros2 launch amr_navigation amr_navigation.launch.py 
cd amr_ws/
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ls /dev/ttyUSB*
clear
ls /dev/ttyUSB*
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_bringup teleop.launch.py 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_bringup teleop.launch.py 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
clear
ros2 launch amr_bringup robot.launch.py 
cleara
clear
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
ros2 launch amr_bringup robot.launch.py 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
ros2 launch amr_bringup robot.launch.py 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
arduino-cli upload -p /dev/ttyUSB1 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
ls /dev/ttyUSB0 
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
cd amr_ws/
colcon build --symlink-install
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
c
colcon build --symlink-install
s
clear
ros2 launch amr_bringup robot.launch.py 
b
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_bringup teleop.launch.py
clear
ros2 launch amr_bringup teleop.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py 
ros2 launch amr_slam slam.launch.py
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
cclear
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/encoimu/encoimu.ino 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_bringup teleop.launch.py 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 run teleop_twist_keyboard teleop_twist_keyboard 
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_bringup teleop.launch.py
clear
s
ros2 run amr_bringup pose 
ros2 launch amr_bringup teleop.launch.py
dae
date
sudo timedatectl set-timezone Asia/Kolkata
date
clear
ros2 launch amr_bringup teleop.launch.py
cd amr_ws/
colcon build --symlink-install
source install/setup.bash 
clear
ros2 launch amr_bringup robot.launch.py 
clear
colcon build
clear
s
ros2 launch amr_bringup robot.launch.py 
clear
c
b
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
colon build --symlink-install
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
clear
date 
clear
c
b
s
ros2 launch amr_bringup robot.launch.py 
b
s
ros2 launch amr_bringup robot.launch.py 
colcon build
s
ros2 launch amr_bringup robot.launch.py 
free -h
top
claer
clear
free -h
ps aux | grep ros
htop
top
clear
top
clear
htopc
cd 
ros2 launch amr_bringup teleop.launch.py 
ros2 launch amr_bringup teleop.launch.py 
clear
cd amr_ws/
c
clear
colcon build --symlink-install
c
colcon build --symlink-install
s
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
s
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
ros2 launch amr_bringup robot.launch.py
clear
cd amr_ws/
s
ros2 run amr_bringup pose 
clear
ros2 run amr_bringup pose 
clear
ros2 run amr_bringup pose 
colcon build --symlink-install
s
clear
ros2 run amr_bringup pose 
clear
ros2 run amr_bringup pose 
clear
htop
clear
ros2 launch amr_bringup robot.launch.py
clear
cd amr_ws/
ros2 run amr_bringup pose 
cd
cd amr_ws/
colcon build
clear
htop
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
ros2 run amr_bringup pose 
clear
ros2 run amr_bringup pose 
clear
ros2 run amr_bringup pose 
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
ros2 run amr_bringup pose 
clear
clear
ros2 launch amr_bringup robot.launch.py
ros2 run amr_bringup pose
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
ros2 run amr_bringup pose
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
htop
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
htp
htop
clear
ros2 launch amr_bringup robot.launch.py
clear
free -h
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
ros2 launch amr_navigation amr_navigation.launch.py 
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/map_1.yaml
b
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/map_1.yaml
cd amr_ws/
b
s
clear
ros2 launch amr_bringup robot.launch.py
cd amr_ws/
c
b
clear
s
clear
cd ..
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/3d/amr_map.yaml 
clear
cd amr_ws/
b
s
ros2 launch amr_bringup robot.launch.py 
clear
cd amr_ws/
c
b
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
s
cllear
clear
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_navigation a_start.launch.py map:=/home/amr/3d/amr_map.yaml 
cler
clear
ros2 launch amr_slam slam.launch.py
ros2 launch amr_navigation a_start.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
ros2 launch amr_navigation amr_navigation.launch.py  map:=/home/amr/maps/IA/amr_map.yaml 
clear
cd maps/
cd 
cd amr_ws/
s
ros2 launch amr_navigation amr_navigation.launch.py  map:=/home/amr/maps/IA/amr_map.yaml 
ros2 launch amr_navigation a  map:=/home/amr/maps/IA/amr_map.yaml 
ros2 launch amr_navigation a_start.launch.py  map:=/home/amr/maps/IA/amr_map.yaml 
ros2 launch amr_navigation amr_navigation.launch.py  map:=/home/amr/maps/IA/amr_map.yaml 
c
colcon build --symlink-install
s
clear
ros2 launch amr_navigation a_start.launch.py  map:=/home/amr/maps/IA/amr_map.yaml 
cccccc
ce;ar
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/map1/map_1.yaml 
ros2 run amr_bringup pose
cd amr_ws/
b
s
ros2 run amr_bringup pose
cd amr_ws/
s
ros2 launch amr_bringup robot.launch.py
b
s
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
s
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
cd s
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml 
cd amr_ws/
b
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/map1/map_1.yaml 
ros2 launch amr_navigation amr_start.launch.py map:=/home/amr/maps/map1/map_1.yaml 
ros2 launch amr_navigation a_start.launch.py map:=/home/amr/maps/map1/map_1.yaml 
clear
screen /dev/ttyUSB0 115200
clear
c
b
s
clear
ros2 launch amr_bringup robot.launch.py
colcon build --symlink-install
s
clear
ros2 run amr_bringup imucontrol 
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
c
b
s
clear
ros2 launch amr_bringup robot.launch.py
b
s
ros2 launch amr_bringup robot.launch.py
clear
sudo apt install ros-humble-imu-filter-madgwick
ros2 launch amr_bringup robot.launch.py
clear
b
s
ros2 launch amr_bringup robot.launch.py
b
clear
ros2 launch amr_bringup robot.launch.py
b
s
clear
ros2 launch amr_bringup robot.launch.py
b
s
ros2 launch amr_bringup robot.launch.py
clear
c
b
s
clear
ros2 launch amr_bringup robot.launch.py
clear
colcon build --symlink-install
sudo reboot 
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/IA/amr_map.yaml
cd amr_ws/
c
colcon build --symlink-install
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
cd amr_ws/
b
c
clear
b
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
b
s
clear
b
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
b
s
ros2 launch amr_bringup robot.launch.py 
clear
cd amr_ws/
b
s
ros2 launch amr_bringup robot.launch.py 
c
b
s
ros2 launch amr_bringup robot.launch.py 
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
clear
c
b
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
b
s
ros2 launch amr_bringup robot.launch.py 
s
b
s
ros2 launch amr_bringup robot.launch.py 
colcon build --symlink-install
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
cd amr_ws/
c
colcon build --symlink-install
s
cler
clear
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation a_start.launch.py 
clear
ros2 launch amr_navigation a_start.launch.py 
clear
ros2 launch amr_navigation a_start.launch.py 
clear
s
ros2 launch amr_navigation a_start.launch.py 
clear
celar
clear
rm -r build/ install/ log/
clear
colcon build --symlink-install
s
clear
ros2 launch amr_bringup bringup.launch.py
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
b
s
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
s
ros2 launch amr_bringup robot.launch.py
clear
s
clea
clear
ros2 launch amr_bringup robot.launch.py
b
s
ros2 run amr_bringup imu
b
s
clear
ros2 run amr_bringup imu
s
ros2 run amr_bringup imu
clear
cd src/
ls
ros2 run amr_bringup imu
b
s
ros2 run amr_bringup imu
clear
cd 
cd amr_ws/
colcon build --symlink-install
s
clear
s
ros2 run amr_bringup imu
clear
ros2 run amr_bringup imu
c;ear
clear
ros2 run amr_bringup imu
b
s
ros2 run amr_bringup imu
s
clear
ros2 run amr_bringup imu
b
s
ros2 run amr_bringup imu
s
cllear
clear
ros2 run amr_bringup imu
b
s
ros2 run amr_bringup imu
colcon build --symlink-install
s
clear
ros2 run amr_bringup imu
clear
ros2 run amr_bringup imu
python3 lsm.py 
clear
python3 lsm.py 
python3 lsm.py
cd 
python3 lsm.py
clear
python3 lsm.py
clear
python3 lsm.py
clear
cd qwiic_lsm6dso_py-master/examples/
python3 qwiic_lsm6dso_ex1_basic_readings.py 
cd
cd 
clear
python3 lsm.py
clear
python3 lsm.py
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/3d/amr_map.yaml
clear
python3 lsm.py 
clear
python3 lsm.py 
clear
python3 lsm.py 
clear
ros2 launch amr_bringup robot.launch.py
clear
cd amr_ws/
b
clear
s
ros2 launch amr_bringup robot.launch.py
clear
s
rm -r build/ install/ log/
colcon build --symlink-install
s
clear
ros2 run amr_bringup imu
clear
ros2 run amr_bringup imu
clear
ros2 run amr_bringup imu
clear
ros2 run amr_bringup imu
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
rm -r build/ install/ log/
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py
colcon build --symlink-install
s
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 run amr_bringup pose
cd amr_ws/
colcon build --symlink-install
s
clear
ros2 run amr_bringup pose
clear
ros2 run amr_bringup pose
clear
ros2 run amr_bringup pose
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/maps/3d/amr_map.yaml
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
cd amr_ws/
s
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
clear
ros2 launch amr_navigation amr_navigation.launch.py map:=/home/amr/amr_map.yaml
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
cd amr_ws/
b
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
c
colcon build --symlink-install
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
ros2 launch amr_navigation amr_navigation.launch.py
cd amr_ws/
s
clear
ros2 launch amr_navigation amr_navigation.launch.py
c;ear
ckear
clear
ros2 launch amr_navigation amr_navigation.launch.py
ls
s
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
cd am
cd amr_ws/
colcon build --symlink-install
clear
s
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
colcon build --symlink-install
s
clear
s
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 launch amr_bringup robot.launch.py 
clear
ros2 run amr_bringup pose
cd amr_ws/
s
ros2 run amr_bringup pose
clear
s
ros2 run amr_bringup pose
clear
ros2 run amr_bringup pose
CLEAR
clear
ros2 run amr_bringup pose
clear
ros2 run amr_bringup pose
cd
cd testing/
python3 speak_text.py 
python3 cam_test.py 
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_bringup robot.launch.py
clear
cd amr_ws/
rm -r build/ install/ log/
b
ls
c
colcon build --symlink-install
clear
s
ros2 launch amr_bringup bringup.launch.py 
clear
ros2 launch amr_bringup bringup.launch.py 
ros2 run amr_bringup pose
clear
ros2 run amr_bringup pose
ros2 launch amr_navigation amr_navigation.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
clear
cd amr_ws/
s
ros2 run amr_bringup pose
ros2 run amr_navigation waypoint_follower 
ros2 run amr_bringup pose
clear
ros2 launch amr_bringup robot.launch.py
clear
ros2 launch amr_navigation amr_navigation.launch.py
htop
clear
ros2 launch amr_bringup teleop.launch.py 
clear
ros2 run amr_bringup pose1
ros2 run amr_bringup stop 
cd amr_ws/
colcon build --symlink-install
s
clear
s
ros2 run amr_bringup stop 
clear
ros2 run amr_bringup stop 
clear
ros2 run amr_bringup stop 
clear
ros2 run amr_bringup stop 
cllear
c;ear
clear
c
colcon build --symlink-install
s
clear
ros2 launch amr_bringup bringup_main.launch.py 
ros2 launch amr_bringup bringup1.launch.py
cd amr_ws/
colcon build
s
clear
ros2 launch amr_bringup robot.launch.py
clear
s
ros2 launch amr_bringup robot.launch.py
clear
s
ros2 launch amr_bringup bringup1.launch.py
clear
clera
clear
ros2 launch amr_bringup teleop.launch.py 
clear
c
colcon build --symlink-install
s
ros2 launch amr_bringup bringup_main.launch.py
clear
s
ros2 launch amr_bringup bringup_main.launch.py
clear
colcon build --symlink-install
s
ros2 launch amr_bringup bringup_main.launch.py
clear
ros2 launch amr_bringup2.launch.py
ros2 launch amr_bringup bringup2.launch.py
clear
ros2 launch amr_bringup bringup_main.launch.py
ros2 launch amr_bringup bringup_main2.launch.py
ros2 launch amr_bringup bringup_main.launch.py
export ROS_DOMAIN_ID=0
export ROS_LOCALHOST_ONLY=0
export ROS_IP=192.168.161.167
[200~ros2 run demo_nodes_py listener
ros2 run demo_nodes_py listener
w
s
source install/setup.bash 
cd amr_ws
source install/setup.bash 
ros2 run amr_bringup pose
ros2 launch amr_bringup bringup_main.launch.py
ros2 launch amr_bringup bringup_main2.launch.py
ros2 launch amr_bringup bringup_main.launch.py
git status
git remote -v
git add arduino_code/
git commit -m "Add Arduino code for robot control with encoders, IMU, and motor control"
git config --global user.name "amr"
ls
git init
git commit -m "Add Arduino code for robot control with encoders, IMU, and motor control"
git config --global user.email "vengatesanjothik@gmail.com"
git config --global user.name "
git config --global user.name "JothikrishnaaVengatesan"
git config --global user.email "jothikrishnaa@example.com"
git add .
git commit -m "Initial commit: add all project files"
git remote add origin https://github.com/JothikrishnaaVengatesan/armsec.git
git push -u origin master
git push -u origin https://github.com/JothikrishnaaVengatesan/armsec.git
git remote add origin https://github.com/JothikrishnaaVengatesan/armsec.git
git push -u origin master
git config --global user.email "vengatesanjothik@gmail.com"
git config --global user.name "JothikrishnaaVengatesan"
git push -u origin master
git init
whoami
ip a
systemctl list-units --type=service
crontab -l
ls
cd testing
ls
cat cam_test.py 
nano /etc/wpa_supplicant/wpa_supplicant.conf
sudo nano /etc/wpa_supplicant/wpa_supplicant.conf
reboot
ip a
ping google.com
sudo nano /etc/wpa_supplicant/wpa_supplicant.conf
ping
ping google.com
reboot
ls /dev/ttyACM* /dev/ttyUSB* 2>/dev/null
sudo usermod -aG dialout $USER
sudo usermod -aG tty $USER
sudo reboot
groups
sudo apt update
arduino-cli board list
ls
cat Commands
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
ls /dev/ttyACM* /dev/ttyUSB*
sudo usermod -a -G dialout $USER
sudo apt update
sudo apt install -y screen
screen /dev/ttyUSB0 115200
source /opot/ros/humble/setup.bash
source /opt/ros/humble/setup.bash
source ~/amr_ws/install/setup.bash
ros2 run telop_twist_keyboard telop_twist_keyboard
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ls
cd amr_ws/
ls
source /opt/ros/humble/setup.bash
cd install
ls
cd ..
source install/setup.bash
ros2 launch amr_bringup bringup_main.launch.py
ros2 launch amr_bringup bringup_main2.launch.py
ros2 launch amr_bringup bringup_main.launch.py
source /opt/ros/humble/setup.bash
source ~/amr_ws/install/setup.bash
ros2 launch amr_bringup bringup_main.launch.py
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export FASTRTPS_DEFAULT_PROFILES_FILE=$HOME/fastdds_no_shm.xml
source /opt/ros/humble/setup.bash
source ~/amr_ws/install/setup.bash
ros2 launch amr_bringup bringup_main.launch.py
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r /cmd_vel:=/cmd_vel
cd arduino_code/
ls
cd robot_control/
cat robot_control.ino 
cd ..
ls
cd final
cat final.ino 
ros2 topic hz /cmd_vel
ros2 topic echo /cmd_vel
ros2 topic info /cmd_vel -v
ros2 topic info /cmd_vel 
ros2 node list | grep -E "imu|control|robot"
ls -l /dev/arduino
sudo lsof /dev/arduino
ros2 topic list | grep encoder
ros2 topic echo /left_encoder_ticks --once
ros2 topic echo /right_encoder_ticks --once
ls -l /dev/arduino
clear
pkill -f imucontrol
pgrep -af imucontrol
pkill -f imucontrol
pgrep -af imucontrol
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export FASTRTPS_DEFAULT_PROFILES_FILE=$HOME/fastdds_no_shm.xml
cat > $HOME/fastdds_no_shm.xml << 'EOF'
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com/XMLSchemas/fastRTPS_Profiles">
  <transport_descriptors>
    <transport_descriptor>
      <transport_id>udp_transport</transport_id>
      <type>UDPv4</type>
    </transport_descriptor>
  </transport_descriptors>

  <participant profile_name="no_shm_participant" is_default_profile="true">
    <rtps>
      <useBuiltinTransports>false</useBuiltinTransports>
      <userTransports>
        <transport_id>udp_transport</transport_id>
      </userTransports>
    </rtps>
  </participant>
</profiles>
EOF

pgrep -af imucontrol
sudo lsof /dev/arduino
ros2 node info /robot_controller_node
ros2 topic info /cmd_vel -v
sudo lsof /dev/arduino
pkill -f "ros2 launch"
pkill -f "amr_bringup"
pkill -f "imucontrol"
pkill -f "robot_controller_node"
pkill -f "teleop"
pkill -f "joy_node"
pkill -f "webserver_pub"
sudo lsof /dev/arduino
sudo kill -9 1441 1550 2554 3009
sudo kill -9 1441 1550 2554
sudo lsof /dev/arduino
pgrep -af imucontrol
sudo kill -9 1441 1550 2554 3009
sudo kill -9 1441 1550 2554
sudo kill -9 1441 1550 2554 3262
sudo kill -9 1441 1550 2554 3292
sudo kill -9 1441 1550 2554
sudo lsof /dev/arduino
pgrep -af imucontrol
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export FASTRTPS_DEFAULT_PROFILES_FILE=$HOME/fastdds_no_shm.xml
source /opt/ros/humble/setup.bash
source ~/amr_ws/install/setup.bash
ros2 launch amr_bringup bringup_main.launch.py
pgrep -af imucontrol
sudo lsof /dev/arduino
ppppkil
exit
cd ~/
ls
cat Commands 
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
for i in {1..30}; do printf "<L:0.50,R:0.50>" > /dev/ttyUSB0; sleep 0.1; done
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
for i in {1..30}; do printf "<L:0.50,R:0.50>" > /dev/ttyUSB0; sleep 0.1; done
printf "<L:0.00,R:0.00>" > /dev/ttyUSB0
sudo lsof /dev/arduino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
for i in {1..30}; do printf "0.2,0.0\n" > /dev/ttyUSB0; sleep 0.1; done
sudo pkill -f imucontrol
sudo pkill -f robot_control
sudo pkill -f webserver_pub
sudo pkill -f amr_camera
sudo lsof /dev/arduino 2>/dev/null || echo "Port is free!"
sudo lsof /dev/ttyUSB0 2>/dev/null || echo "Port is free!"
arduino-cli compile --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
for i in {1..30}; do printf "<L:0.50,R:0.50>" > /dev/ttyUSB0; sleep 0.1; done
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/robot_control/robot_control.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
for i in {1..50}; do printf "0.2,0.0\n" > /dev/ttyUSB0; sleep 0.1; done
stty -F /dev/ttyUSB0 9600 cs8 -cstopb -parenb raw -echo -hupcl
stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb raw -echo -hupcl
stty -F /dev/ttyUSB0 9600 cs8 -cstopb -parenb raw -echo -hupcl
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ./arduino_code/enco/enco.ino
sleep 3
stty -F /dev/ttyUSB0 9600 cs8 -cstopb -parenb raw -echo -hupcl
sleep 1
exec 3>/dev/ttyUSB0
for i in $(seq 1 50); do     printf "0.2,0.0\n" >&3;     sleep 0.1; done
exec 3>/dev/ttyUSB0
for i in $(seq 1 50); do     printf "0.2,0.0\n" >&3;     sleep 0.1; done
exec 3>&-
exec 3>/dev/ttyUSB0
for i in $(seq 1 50); do printf "0.2,0.0\n" >&3; sleep 0.1; done
arduino-cli compile --fqbn arduino:avr:uno ~/arduino_code/enco/enco.ino
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno ~/arduino_code/enco/enco.ino
screen /dev/ttyUSB0 115200
# Terminal 2: Navigation (wait 10 seconds after Terminal 1)
source ~/amr_ws/install/setup.bash
ros2 launch amr_navigation amr_navigation.launch.py
source ~/amr_ws/install/setup.bash
ros2 launch amr_bringup teleop.launch.py
source ~/amr_ws/install/setup.bash
ros2 launch amr_slam slam.launch.py
source ~/amr_ws/install/setup.bash
ros2 launch amr_navigation amr_navigation.launch.py
source ~/amr_ws/install/setup.bash
ros2 launch amr_navigation amr_navigation.launch.py
source ~/amr_ws/install/setup.bash
ros2 topic echo /cmd_vel
cat /dev/ttyUSB0 &
sudo reboot
