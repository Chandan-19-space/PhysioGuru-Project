import sys
import os
import random
import getpass
from datetime import datetime, timedelta

# Ensure we can import from the app directory
sys.path.append(os.getcwd())

from app.database.session import SessionLocal
from app.database import models
from app.core.security import verify_password

def seed():
    db = SessionLocal()
    print("PhysioGuru Data Seeder")
    print("-------------------------")

    # 1. Ask for Credentials
    email = input("Enter User Email: ").strip()
    password = getpass.getpass("Enter User Password: ").strip()

    # 2. Verify User
    print("\nVerifying credentials...")
    user = db.query(models.User).filter(models.User.email == email).first()

    if not user:
        print(f"❌ Error: User with email '{email}' not found in database.")
        print("   Please Sign Up via the frontend first.")
        return

    if not verify_password(password, user.hashed_password):
        print("❌ Error: Invalid password.")
        return

    print(f"✅ Authenticated as: {user.full_name} (ID: {user.id})")
    print("Starting data generation for this account...")

    # 3. WIPE OLD DATA (Only for this specific user)
    print(f"   - Clearing old session history for {user.email}...")
    db.query(models.WorkoutSession).filter(models.WorkoutSession.user_id == user.id).delete()
    db.query(models.AdaptivePlan).filter(models.AdaptivePlan.user_id == user.id).delete()
    db.commit()

    # 4. Generate Daily Data for LAST 7 DAYS (Guaranteed)
    print("   - Generating data for the last 7 days...")
    
    muscle_groups = ["Legs", "Arms", "Core", "Shoulders"]
    
    # Create a session for EVERY day in the last week
    for i in range(7):
        session_date = datetime.utcnow() - timedelta(days=i)
        
        # Make the curve look nice (Sine wave-ish data)
        base_accuracy = 85
        variance = (i % 3) * 5 
        accuracy = base_accuracy + variance if i % 2 == 0 else base_accuracy - variance
        
        # Ensure bounds
        accuracy = min(99, max(60, accuracy))
        
        # Randomize other stats
        duration_mins = random.randint(15, 60)
        reps = random.randint(30, 150)
        calories = int(reps * 0.4 + duration_mins * 2)

        # Muscle focus distribution
        main_focus = random.choice(muscle_groups)
        focus_data = { "Legs": 0, "Arms": 0, "Core": 0, "Shoulders": 0 }
        focus_data[main_focus] = int(duration_mins * 0.6)
        remaining = duration_mins - focus_data[main_focus]
        secondary = random.choice([m for m in muscle_groups if m != main_focus])
        focus_data[secondary] = remaining

        # Generate specific exercise logs with their own accuracies
        ex_1_reps = reps // 2
        ex_2_reps = reps - ex_1_reps
        
        # Randomize individual exercise accuracy close to overall average
        acc_1 = min(100, max(0, accuracy + random.randint(-5, 5)))
        acc_2 = min(100, max(0, accuracy + random.randint(-5, 5)))

        exercise_log = [
            {
                "exercise": "Squats" if main_focus == "Legs" else "Seated Arm Raise (Left)", 
                "reps": ex_1_reps, 
                "sets": 3,
                "avg_accuracy": acc_1
            }, 
            {
                "exercise": "Lunges" if main_focus == "Legs" else "Standing Arm Abduction (Right)", 
                "reps": ex_2_reps, 
                "sets": 3,
                "avg_accuracy": acc_2
            }
        ]

        # Create Session Object
        session = models.WorkoutSession(
            user_id=user.id,
            date=session_date,
            duration_seconds=duration_mins * 60,
            total_reps=reps,
            avg_accuracy=float(accuracy),
            calories_burned=calories,
            muscle_focus=focus_data,
            exercise_log=exercise_log
        )
        db.add(session)

    # 5. Generate a Dummy Adaptive Plan
    print("   - Generating AI Adaptive Plan...")
    
    markdown_plan = """
Here is your adaptive plan for this week based on your recent performance.

| Exercise | Sets x Reps | Why It Helps |
| :--- | :--- | :--- |
| **Seated Leg Raise** | 3 x 10 | Strengthens quadriceps without knee strain. |
| **Hamstring Curls** | 3 x 12 | Improves flexibility and posterior chain strength. |
| **Glute Bridges** | 3 x 15 | Stabilizes the pelvis to reduce knee load. |
| **Calf Raises** | 2 x 20 | Supports ankle stability and balance. |

### Tips for Recovery
*   **Warm up** for 5 minutes before starting.
*   **Ice your injured area** if you feel swelling after the session.
*   **Hydrate** well; aim for 3L of water today.
    """

    plan = models.AdaptivePlan(
        user_id=user.id,
        created_at=datetime.utcnow(),
        plan_content={"raw_markdown": markdown_plan}
    )
    db.add(plan)

    db.commit()
    print("✅ Seeding Complete! Refresh your Dashboard.")

if __name__ == "__main__":
    seed()