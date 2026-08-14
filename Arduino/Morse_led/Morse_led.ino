const int LED_PIN = 13;

const int DOT_TIME = 200;
const int DASH_TIME = 600;

void setup() {
  pinMode(LED_PIN, OUTPUT);

  Serial.begin(9600);
}

void blinkDot() {
  digitalWrite(LED_PIN, HIGH);
  delay(DOT_TIME);
  digitalWrite(LED_PIN, LOW);
  delay(DOT_TIME);
}

void blinkDash() {
  digitalWrite(LED_PIN, HIGH);
  delay(DASH_TIME);
  digitalWrite(LED_PIN, LOW);
  delay(DOT_TIME);
}

void loop() {

  if (Serial.available()) {

    String morse = Serial.readStringUntil('\n');

    Serial.print("Received: ");
    Serial.println(morse);

    for (int i = 0; i < morse.length(); i++) {

      char c = morse[i];

      if (c == '.') {
        blinkDot();
      }

      else if (c == '-') {
        blinkDash();
      }

      else if (c == ' ') {
        // Letter gap
        delay(400);
      }

      else if (c == '/') {
        // Word gap
        delay(1000);
      }
    }
  }
}

