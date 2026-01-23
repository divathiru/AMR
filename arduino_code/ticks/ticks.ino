// Simple Arduino code to get encoder ticks from left and right motors
// with inverted values and structured serial output for ROS2

// Define encoder pins
const int leftEncoderPinA = 2;   // Left encoder output A connected to pin 2
const int leftEncoderPinB = 4;   // Left encoder output B connected to pin 4
const int rightEncoderPinA = 3;  // Right encoder output A connected to pin 3
const int rightEncoderPinB = 5;  // Right encoder output B connected to pin 5

// Variables for encoder counting
volatile long leftEncoderTicks = 0;   // Current left encoder ticks
volatile long rightEncoderTicks = 0;  // Current right encoder ticks

// Timing variables
unsigned long prevTime = 0;           // Previous time measurement
unsigned long measureInterval = 50;   // Measurement interval in milliseconds (50ms for faster updates)

void setup() {
  // Initialize serial communication with higher baud rate
  Serial.begin(115200);
  
  // Set encoder pins as inputs with internal pull-up resistors
  pinMode(leftEncoderPinA, INPUT_PULLUP);
  pinMode(leftEncoderPinB, INPUT_PULLUP);
  pinMode(rightEncoderPinA, INPUT_PULLUP);
  pinMode(rightEncoderPinB, INPUT_PULLUP);
  
  // Attach interrupts to the encoder pins
  attachInterrupt(digitalPinToInterrupt(leftEncoderPinA), handleLeftEncoder, CHANGE);
  attachInterrupt(digitalPinToInterrupt(rightEncoderPinA), handleRightEncoder, CHANGE);
  
  prevTime = millis();
}

void loop() {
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