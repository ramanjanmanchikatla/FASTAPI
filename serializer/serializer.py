def convertBlog(blog)-> dict:
    return {
        "id": str(blog["_id"]),
        "title": str(blog["title"]),
        "description": str(blog["description"]),
        "content": str(blog["content"]),
        "author": str(blog["author"]),
    }

def convertBlogList(blogs) -> list:
    return [convertBlog(blog) for blog in blogs]