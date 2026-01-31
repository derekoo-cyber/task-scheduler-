from database import SessionLocal
import models
import datetime
import time
from task_handler import process_task  # Import the task handler

MAX_RETRIES = 3
RETRY_DELAY = 60  # seconds

def worker():
    while True:
        db = SessionLocal()
        try:
            now = datetime.datetime.now()
            task = db.query(models.Task).filter(
                models.Task.status == "pending", 
                models.Task.scheduled_at <= now
            ).first()
            
            if task:
                try:
                    print(f"Processing task {task.id} (type: {task.task_type})...")
                    task.status = "running"
                    db.commit()
                    
                    # Process the task using the handler
                    result = process_task(task)
                    
                    task.status = "completed"
                    task.completed_at = datetime.datetime.now()
                    db.commit()
                    print(f"Task {task.id} finished successfully.")
                    
                except Exception as e:
                    print(f"Error processing task {task.id}: {e}")
                    
                    # Retry logic
                    if task.retries < MAX_RETRIES:
                        task.status = "pending"  # Retry it
                        task.retries += 1
                        task.scheduled_at = datetime.datetime.now() + datetime.timedelta(seconds=RETRY_DELAY)
                        task.error_message = f"Retry {task.retries}/{MAX_RETRIES}: {str(e)}"
                        db.commit()
                        print(f"Task {task.id} will retry in {RETRY_DELAY}s (attempt {task.retries}/{MAX_RETRIES})")
                    else:
                        # Max retries reached
                        task.status = "failed"
                        task.error_message = f"Failed after {MAX_RETRIES} retries: {str(e)}"
                        db.commit()
                        print(f"Task {task.id} failed after {MAX_RETRIES} retries")
                    
            else:
                print("No tasks found. Sleeping....")
                time.sleep(10)
        
        except Exception as e:
            print(f"Database error: {e}")
            db.rollback()
            time.sleep(10)
            
        finally:
            db.close()

if __name__ == "__main__":
    print("Worker started. Press Ctrl+C to stop.")
    try:
        worker()
    except KeyboardInterrupt:
        print("\nWorker stopped.")
