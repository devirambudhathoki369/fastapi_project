from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

student = {
    "101" : { "name": "Alice", "marks": 85, "grade": "A" },
    "102" : { "name": "Bob", "marks": 78, "grade": "B+" },
    "103" : { "name": "Charlie", "marks": 92, "grade": "A+" }
}

class MarksSubmission(BaseModel):
    student_id: str
    marks: int
    subject: str

@app.get("/students/{student_id}")
def get_student(student_id: str):
    if student_id in student:
        return student[student_id]
    raise HTTPException(status_code=404, detail="Student not found")

@app.post("/submit_marks")
def submit_marks(submission: MarksSubmission):
    if submission.student_id not in student:
        raise HTTPException(status_code=404, detail="Student not found")

    if submission.marks> 100 or submission.marks < 0:
        raise HTTPException(status_code=400, detail="Marks must be between 0 and 100")

    if submission.subject.strip() == "":
        raise HTTPException(status_code=400, detail="Subject cannot be empty")
    try:
        student[submission.student_id]["marks"] = submission.marks
        return {
                "message": "Marks submitted successfully",
                "student": student[submission.student_id]["name"],
                "marks": submission.marks
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail="An error occurred while submitting marks")
    

    