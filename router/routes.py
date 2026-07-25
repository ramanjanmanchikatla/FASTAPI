from fastapi import APIRouter
from config.database import blog_collections, user_collections
from model.blog import Blog
from serializer.serializer import convertBlogList, convertBlog
from model.user import User


## need serilizer to convert the data from mongodb to json format

router = APIRouter()


@router.get("/")
def home():
    return {"status": "success", "message": "Welcome to the FastAPI application!"}


@router.post("/new/blog")
def create_blog(blog: Blog):
    blog_dict = blog.model_dump()
    result = blog_collections.insert_one(blog_dict)
    return {"status": "success", "message": "Blog created successfully!", "blog_id": str(result.inserted_id)}

@router.get("/blogs")
def get_blogs():
    blogs = blog_collections.find()
    return {"status": "success", "blogs": convertBlogList(blogs)}

@router.get("/blog/{author}")
def get_blog(author: str):
    blog = blog_collections.find_one({"author": author})
    if blog:
        return {"status": "success", "blog": convertBlog(blog)}
    else:
        return {"status": "error", "message": "Blog not found."}

@router.put("/blog/{author}")
def update_blog(author:str,blog:Blog):

    result=blog_collections.update_one(
        {"author":author},
        {
            "$set":blog.model_dump()
        }
    )

    if result.matched_count==0:
        return {"message":"Blog not found"}

    return {"message":"Updated Successfully"}

@router.delete("/blog/{author}")
def delete_blog(author:str):

    result=blog_collections.delete_one(
        {"author":author}
    )

    if result.deleted_count==0:
        return {"message":"Blog not found"}

    return {"message":"Deleted Successfully"}


