#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Initialize the LCD with I2C address 0x27 and 16x2 dimensions
LiquidCrystal_I2C lcd(0x27, 16, 2);

// Pin assignments for LEDs, buzzer, and pushbuttons
const int greenLED = 7; // Green LED for correct letter
const int redLED = 8;   // Red LED for incorrect letter
const int buzzer = 9;   // Buzzer for incorrect letter
const int buttonGame = 2; // Pushbutton for game mode
const int buttonTraining = 4; // Pushbutton for training mode

String progress = "";    // Current progress in guessing the word
String targetWord = "";  // Target word to guess
bool gameWon = false;    // Game status

void setup() {
  lcd.init();
  lcd.backlight();
  pinMode(greenLED, OUTPUT);
  pinMode(redLED, OUTPUT);
  pinMode(buzzer, OUTPUT);
  pinMode(buttonGame, INPUT_PULLUP);
  pinMode(buttonTraining, INPUT_PULLUP);
  Serial.begin(9600);

  // Display startup message
  lcd.setCursor(0, 0);
  lcd.print("Sign Language");
  lcd.setCursor(0, 1);
  lcd.print("Game Ready!");
  delay(2000);
  lcd.clear();

  // Display mode selection message
  lcd.setCursor(0, 0);
  lcd.print("Choose Mode:");
  lcd.setCursor(0, 1);
  lcd.print("Game or Training");
}

void loop() {
  // Wait for mode selection
  String mode = "";

  while (mode == "") {
    lcd.setCursor(0, 0);
    lcd.print("Choose Mode:");
    lcd.setCursor(0, 1);
    lcd.print("Game or Training");
    if (digitalRead(buttonGame) == LOW) {
      mode = "game";
    } else if (digitalRead(buttonTraining) == LOW) {
      mode = "training";
    }
  }

  // Display selected mode
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Mode Selected:");
  lcd.setCursor(0, 1);
  lcd.print(mode);
  delay(2000);
  lcd.clear();

  // Send selected mode to Python
  Serial.println(mode);

  // Start the game or training mode
  if (mode == "game") {
    startGameMode();
  } else if (mode == "training") {
    startTrainingMode();
  }
}

void startGameMode() {
  // Game mode logic
  targetWord = ""; // Reset target word
  progress = ""; // Reset progress
  while (true) {
    if (Serial.available()) {
      String message = Serial.readStringUntil('\n'); // Read the incoming message

      if (message.startsWith("W:")) { // New game word
        targetWord = message.substring(2); // Extract the word
        startNewGame(targetWord);
      } else if (message.startsWith("G:")) { // Progress update
        progress = message.substring(2); // Extract the progress string
        updateProgress();
      } else if (message.startsWith("X:")) { // Incorrect guess
        incorrectGuess();
      } else if (message == "WIN") { // Win signal
        displayWin();
      } else if (message == "GREEN") { // Turn on green LED
        correctGuess();
      } else if (message == "LOSE") { // Time's up
        TimeUp();
      } else if (message == "RESTART") { // Restart command
        lcd.clear();
        lcd.setCursor(0, 0);
        lcd.print("Restarting...");
        delay(2000);
        lcd.clear();
        return; // Exit the current mode and restart
      }
    }
  }
}

void startTrainingMode() {
  // Training mode logic
  while (true) {
    if (Serial.available()) {
      String message = Serial.readStringUntil('\n'); // Read the incoming message

      if (message.startsWith("TRAIN:LETTER:")) { // New training letter
        String letter = message.substring(13); // Extract the letter
        displayLetter(letter);
      } else if (message == "TRAIN:CORRECT") { // Correct guess
        trainingFeedback(true);
      } else if (message == "TRAIN:INCORRECT") { // Incorrect guess
        trainingFeedback(false);
      } else if (message == "RESTART") { // Restart command
        lcd.clear();
        lcd.setCursor(0, 0);
        lcd.print("Restarting...");
        delay(2000);
        lcd.clear();
        return; // Exit the current mode and restart
      }
    }
  }
}

void startNewGame(String word) {
  progress = String(word.length(), '_'); // Initialize progress with underscores
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Word: ");
  lcd.print(word); // Display the target word
  lcd.setCursor(0, 1);
  lcd.print("Progress: ");
  lcd.print(progress); // Show initial progress
}

void updateProgress() {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Word: ");
  lcd.print(targetWord); // Display the target word
  lcd.setCursor(0, 1);
  lcd.print("Progress: ");
  lcd.print(progress); // Update the progress on the LCD
}

void incorrectGuess() {
  digitalWrite(redLED, HIGH);
  digitalWrite(buzzer, HIGH);
  delay(400);
  digitalWrite(redLED, LOW);
  digitalWrite(buzzer, LOW);
}

void correctGuess() {
  digitalWrite(greenLED, HIGH);
  delay(500);
  digitalWrite(greenLED, LOW);
}

void displayWin() {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("You Won!");
  digitalWrite(greenLED, HIGH);
  digitalWrite(buzzer, HIGH);
  delay(2000);
  digitalWrite(greenLED, LOW);
  digitalWrite(buzzer, LOW);
}

void displayLetter(String letter) {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Letter:");
  lcd.print(letter);
}

void trainingFeedback(bool correct) {
  if (correct) {
    lcd.setCursor(0, 1);
    lcd.print("Correct!     ");
    correctGuess();
  } else {
    lcd.setCursor(0, 1);
    lcd.print("Incorrect!   ");
    incorrectGuess();
  }
  delay(2000);
}

void TimeUp() {
  lcd.setCursor(0, 0);
  lcd.print("Time's up!    ");
  lcd.setCursor(0, 1);
  lcd.print("Try again :)    ");
  incorrectGuess();
  delay(2000);
  lcd.clear();
}
