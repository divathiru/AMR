// Arduino code for robot joystick teleop control with encoder tracking and IMU data

#include "SparkFunLSM6DSO.h"
#include "Wire.h"

// Motor pins
#define ENA 10 // Enable Motor A (PWM pin)
#define IN2 9  // Motor A Direction 1
#define IN1 8  // Motor A Direction 2
#define ENB 11 // Enable Motor B (PWM pin)
#define IN4 13 // Motor B Direction 1
#define IN3 12 // Motor B Direction 2

// Define encoder pins
const int leftEncoderPinA = 2;   // Left encoder output A connected to pin 2
const int leftEncoderPinB = 4;   // Left encoder output B connected to pin 4
const int rightEncoderPinA = 3;  // Right encoder output A connected to pin 3
const int rightEncoderPinB = 5;  // Right encoder output B connected to pin 5

// Variables for encoder counting
volatile long leftEncoderTicks = 0;   // Current left encoder ticks
volatile long rightEncoderTicks = 0;  // Current right encoder ticks

// Timing variables
unsigned long prevTime = 0;           // Previous time measurement for encoders
unsigned long prevIMUTime = 0;        // Previous time measurement for IMU
unsigned long measureInterval = 50;   // Measurement interval in milliseconds (50ms for faster updates)
unsigned long imuInterval = 100;      // IMU measurement interval (100ms)

// Command variables
unsigned long lastCommandTime = 0;
const unsigned long commandTimeout = 500; // 500ms timeout

// Serial communication
const byte numChars = 32;
char receivedChars[numChars];
boolean newData = false;
float leftSpeed = 0;  // Range -1.0 to 1.0
float rightSpeed = 0; // Range -1.0 to 1.0

// IMU object
LSM6DSO myIMU;
int imuData;

void setup() {
  // Initialize serial communication with higher baud rate
  Serial.begin(115200);
  
  // Set encoder pins as inputs with internal pull-up resistors
  pinMode(leftEncoderPinA, INPUT_PULLUP);
  pinMode(leftEncoderPinB, INPUT_PULLUP);
  pinMode(rightEncoderPinA, INPUT_PULLUP);
  pinMode(rightEncoderPinB, INPUT_PULLUP);
  
  // Set motor control pins as outputs
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  
  // Initially stop motors
  stopMotors();
  
  // Attach interrupts to the encoder pins
  attachInterrupt(digitalPinToInterrupt(leftEncoderPinA), handleLeftEncoder, CHANGE);
  attachInterrupt(digitalPinToInterrupt(rightEncoderPinA), handleRightEncoder, CHANGE);
  
  // Initialize IMU
  Wire.begin();
  delay(500);
  
  if (myIMU.begin()) {
    Serial.println("IMU connected successfully");
  } else {
    Serial.println("Could not connect to IMU");
  }
  
  if (myIMU.initialize(SOFT_INT_SETTINGS)) {
    Serial.println("IMU settings loaded");
  }
  
  prevTime = millis();
  prevIMUTime = millis();
  
  Serial.println("Robot Control with IMU Ready");
}

void loop() {
  // Check for incoming commands
  recvWithStartEndMarkers();
  if (newData) {
    parseData();
    newData = false;
    lastCommandTime = millis();
    updateMotors();
  }
  
  // Safety timeout - stop motors if no command received for a while
  if (millis() - lastCommandTime > commandTimeout) {
    if (leftSpeed != 0 || rightSpeed != 0) {
      leftSpeed = 0;
      rightSpeed = 0;
      updateMotors();
    }
  }
  
  // Send encoder ticks at regular intervals
  unsigned long currentTime = millis();
  
  if (currentTime - prevTime >= measureInterval) {
    // Invert the values (multiply by -1)
    long invertedLeftTicks = -leftEncoderTicks;
    long invertedRightTicks = -rightEncoderTicks;
    
    // Send data in a structured format that's easy for ROS2 to parse
    // Format: "encoder_data:left_ticks,right_ticks"
    Serial.print("encoder_data:");
    Serial.print(invertedLeftTicks);
    Serial.print(",");
    Serial.println(invertedRightTicks);
    
    // Update previous time
    prevTime = currentTime;
  }
  
  // Read and send IMU data at regular intervals
  if (currentTime - prevIMUTime >= imuInterval) {
    readIMUData();
    prevIMUTime = currentTime;
  }
}

void readIMUData() {
  imuData = myIMU.listenDataReady();
  
  if (imuData == ALL_DATA_READY) {
    // Read accelerometer and gyroscope data
    float accelX = myIMU.readFloatAccelX();
    float accelY = myIMU.readFloatAccelY();
    float accelZ = myIMU.readFloatAccelZ();
    float gyroX = myIMU.readFloatGyroX();
    float gyroY = myIMU.readFloatGyroY();
    float gyroZ = myIMU.readFloatGyroZ();
    float tempF = myIMU.readTempF();
    
    // Send IMU data in a structured format
    // Format: "imu_data:accelX,accelY,accelZ,gyroX,gyroY,gyroZ,tempF"
    Serial.print("imu_data:");
    Serial.print(accelX, 3); Serial.print(",");
    Serial.print(accelY, 3); Serial.print(",");
    Serial.print(accelZ, 3); Serial.print(",");
    Serial.print(gyroX, 3); Serial.print(",");
    Serial.print(gyroY, 3); Serial.print(",");
    Serial.print(gyroZ, 3); Serial.print(",");
    Serial.println(tempF, 3);
  }
}

void recvWithStartEndMarkers() {
  static boolean recvInProgress = false;
  static byte ndx = 0;
  char startMarker = '<';
  char endMarker = '>';
  char rc;
  
  while (Serial.available() > 0 && newData == false) {
    rc = Serial.read();
    
    if (recvInProgress == true) {
      if (rc != endMarker) {
        receivedChars[ndx] = rc;
        ndx++;
        if (ndx >= numChars) {
          ndx = numChars - 1;
        }
      }
      else {
        receivedChars[ndx] = '\0'; // terminate the string
        recvInProgress = false;
        ndx = 0;
        newData = true;
      }
    }
    else if (rc == startMarker) {
      recvInProgress = true;
    }
  }
}

void parseData() {
  // Format: <L:value,R:value>
  // Example: <L:0.5,R:-0.3>
  
  char *strtokIndx; // this is used by strtok() as an index
  
  strtokIndx = strtok(receivedChars, ":");
  if (strcmp(strtokIndx, "L") == 0) {
    strtokIndx = strtok(NULL, ",");
    leftSpeed = atof(strtokIndx);
    
    strtokIndx = strtok(NULL, ":");
    if (strcmp(strtokIndx, "R") == 0) {
      strtokIndx = strtok(NULL, ",");
      rightSpeed = atof(strtokIndx);
    }
  }
  
  // Constrain values
  leftSpeed = constrain(leftSpeed, -1.0, 1.0);
  rightSpeed = constrain(rightSpeed, -1.0, 1.0);
}

void updateMotors() {
  // Left motor control
  int leftPWM = abs(leftSpeed) * 255;
  if (leftSpeed > 0) {
    // Forward
    digitalWrite(IN1, HIGH);
    digitalWrite(IN2, LOW);
  } else if (leftSpeed < 0) {
    // Backward
    digitalWrite(IN1, LOW);
    digitalWrite(IN2, HIGH);
  } else {
    // Stop
    digitalWrite(IN1, LOW);
    digitalWrite(IN2, LOW);
  }
  analogWrite(ENA, leftPWM);
  
  // Right motor control
  int rightPWM = abs(rightSpeed) * 255;
  if (rightSpeed > 0) {
    // Forward
    digitalWrite(IN3, HIGH);
    digitalWrite(IN4, LOW);
  } else if (rightSpeed < 0) {
    // Backward
    digitalWrite(IN3, LOW);
    digitalWrite(IN4, HIGH);
  } else {
    // Stop
    digitalWrite(IN3, LOW);
    digitalWrite(IN4, LOW);
  }
  analogWrite(ENB, rightPWM);
}

void stopMotors() {
  // Stop both motors
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, 0);
  
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
  analogWrite(ENB, 0);
}

// Interrupt function for left encoder
void handleLeftEncoder() {
  // Read both pins
  int a = digitalRead(leftEncoderPinA);
  int b = digitalRead(leftEncoderPinB);
  
  // Use XOR to determine direction
  if (a == b) {
    // Clockwise rotation
    leftEncoderTicks++;
  } else {
    // Counter-clockwise rotation
    leftEncoderTicks--;
  }
}

// Interrupt function for right encoder
void handleRightEncoder() {
  // Read both pins
  int a = digitalRead(rightEncoderPinA);
  int b = digitalRead(rightEncoderPinB);
  
  // Use XOR to determine direction
  if (a == b) {
    // Clockwise rotation
    rightEncoderTicks++;
  } else {
    // Counter-clockwise rotation
    rightEncoderTicks--;
  }
}