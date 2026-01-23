
// Motor pins
#define ENA 10 // Enable Motor A (PWM pin)
#define IN1 8  // Motor A Direction 1
#define IN2 9  // Motor A Direction 2
#define ENB 11  // Enable Motor B (PWM pin)
#define IN3 12  // Motor B Direction 1
#define IN4 13 // Motor B Direction 2

// Encoder pins
#define ENCODER_A_PIN_A 2  // Interrupt pin
#define ENCODER_A_PIN_B 4
#define ENCODER_B_PIN_A 3  // Interrupt pin
#define ENCODER_B_PIN_B 5

// Constants
#define SERIAL_BAUD_RATE 115200
#define MAX_MOTOR_SPEED 175 // Max PWM value
#define WHEEL_SEPARATION 0.38 // Distance between wheels in meters
#define WHEEL_RADIUS 0.05    // Wheel radius in meters
#define TICKS_PER_REVOLUTION 192 // Encoder ticks per revolution (adjust for your encoder)

// Variables
volatile long encoder_count_a = 0;
volatile long encoder_count_b = 0;
unsigned long last_command_time = 0;
const unsigned long COMMAND_TIMEOUT = 1000; // ms

void setup() {
  // Initialize Serial
  Serial.begin(SERIAL_BAUD_RATE);
  
  // Motor control pins
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  
  // Encoder pins
  pinMode(ENCODER_A_PIN_A, INPUT_PULLUP);
  pinMode(ENCODER_A_PIN_B, INPUT_PULLUP);
  pinMode(ENCODER_B_PIN_A, INPUT_PULLUP);
  pinMode(ENCODER_B_PIN_B, INPUT_PULLUP);
  
  // Attach interrupts for encoders
  attachInterrupt(digitalPinToInterrupt(ENCODER_A_PIN_A), countEncoderA, CHANGE);
  attachInterrupt(digitalPinToInterrupt(ENCODER_B_PIN_A), countEncoderB, CHANGE);
  
  // Stop motors at startup
  stopMotors();
  
  Serial.println("Arduino robot controller initialized");
}

void loop() {
  // Check for incoming commands from Raspberry Pi
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    parseCommand(command);
    last_command_time = millis();
  }
  
  // Safety feature: stop motors if no command received for some time
  if (millis() - last_command_time > COMMAND_TIMEOUT) {
    stopMotors();
  }
  
  // Send encoder data back to RPI every 100ms
  static unsigned long last_encoder_send = 0;
  if (millis() - last_encoder_send > 100) {
    sendEncoderData();
    last_encoder_send = millis();
  }
}

void parseCommand(String command) {
  // Expected format: "v,w" - linear velocity (m/s), angular velocity (rad/s)
  int commaIndex = command.indexOf(',');
  
  if (commaIndex > 0) {
    float linear_velocity = command.substring(0, commaIndex).toFloat();
    float angular_velocity = command.substring(commaIndex + 1).toFloat();
    
    // Calculate wheel velocities using differential drive kinematics
    float left_wheel_velocity = linear_velocity - (angular_velocity * WHEEL_SEPARATION / 2.0);
    float right_wheel_velocity = linear_velocity + (angular_velocity * WHEEL_SEPARATION / 2.0);
    
    // Convert to motor speeds
    int left_speed = velocityToMotorPWM(left_wheel_velocity);
    int right_speed = velocityToMotorPWM(right_wheel_velocity);
    
    // Set motor directions and speeds
    setMotorA(left_speed);
    setMotorB(right_speed);
  }
}

int velocityToMotorPWM(float velocity) {
  // Convert velocity (m/s) to PWM value
  int pwm = (int)(velocity / (2 * PI * WHEEL_RADIUS) * MAX_MOTOR_SPEED);
  
  // Constrain PWM value
  pwm = constrain(pwm, -MAX_MOTOR_SPEED, MAX_MOTOR_SPEED);
  
  return pwm;
}

void setMotorA(int speed) {
  if (speed > 0) {
    digitalWrite(IN1, HIGH);
    digitalWrite(IN2, LOW);
  } else {
    digitalWrite(IN1, LOW);
    digitalWrite(IN2, HIGH);
  }
  analogWrite(ENA, abs(speed));
}

void setMotorB(int speed) {
  if (speed > 0) {
    digitalWrite(IN3, HIGH);
    digitalWrite(IN4, LOW);
  } else {
    digitalWrite(IN3, LOW);
    digitalWrite(IN4, HIGH);
  }
  analogWrite(ENB, abs(speed));
}

void stopMotors() {
  analogWrite(ENA, 0);
  analogWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void countEncoderA() {
  // Read the value of the encoder pin B when A changes
  if (digitalRead(ENCODER_A_PIN_A) == digitalRead(ENCODER_A_PIN_B)) {
    encoder_count_a--;
  } else {
    encoder_count_a++;
  }
}

void countEncoderB() {
  // Read the value of the encoder pin B when A changes
  if (digitalRead(ENCODER_B_PIN_A) == digitalRead(ENCODER_B_PIN_B)) {
    encoder_count_b--;
  } else {
    encoder_count_b++;
  }
}

void sendEncoderData() {
  // Send encoder counts to RPI
  Serial.print("e:");
  Serial.print(encoder_count_a);
  Serial.print(",");
  Serial.println(encoder_count_b);
}