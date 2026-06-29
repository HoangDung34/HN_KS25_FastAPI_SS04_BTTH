from fastapi import FastAPI
from typing import Optional

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_course():
    return {
       "message": "Lấy danh sách khóa học thành công",
       "data": courses
    }

@app.get("/courses/search")
def search_course(mode: Optional[str] = None, category: Optional[str] = None):
    lst = []
    
    for course in courses:
        if category is None and course['mode'] == mode:
            lst.append(course)
        elif course['category'] == category and mode is None:
            lst.append(course)
        elif course['mode'] == mode and course['category'] == category:
            lst.append(course)
    
    if len(lst) == 0:
        return {"message": "Không tìm thấy khóa học"}
    else:
        return lst


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course['id'] == course_id:
            return course
            
    return {"message": "Không tìm thấy khóa học"}
        

