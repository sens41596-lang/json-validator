# JSON Validator Script

## Project Title & Goal
This project validates user profile data stored in a JSON file and identifies invalid records based on email format and age rules.

## Setup Instructions
1. Ensure Python is installed on your system.
2. Place `main.py` and `users.json` in the same folder.
3. Open a terminal in the project directory.
4. Run the following command:
   python main.py

## The Logic (How I Thought)
I used Python’s built-in `json` module to read the user data from a JSON file.  
Each user record is checked against two validation rules:
- The email must contain both `@` and `.` characters.
- The age must be greater than 0.

If a user fails any validation rule, the script prints the user ID along with the reason for failure.  
This approach keeps the solution simple, readable, and aligned with the problem requirements.

**Hardest Bug Faced and How I Fixed It:**  
The main challenge was ensuring the output strictly matched the problem statement by printing only invalid users.  
I solved this by avoiding any extra output and printing messages only when a validation rule fails.

## Output Screenshots
![JSON Validation Output](screenshots/output.png)

## Future Improvements
If I had two more days, I would:
- Use regular expressions for more accurate email validation.
- Save invalid user records into a separate JSON report.
- Add unit tests to automatically verify the validation logic.
