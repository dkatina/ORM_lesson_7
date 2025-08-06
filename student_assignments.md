# Lesson 7: CRUD Operations with SQLAlchemy - In-Class Assignments

## Overview
These assignments are designed to be completed during the lesson as you follow along with the instructor. Each assignment corresponds to a specific part of the lesson and builds upon the previous concepts.

## Setup Instructions
1. Make sure you have the required dependencies installed:
   ```bash
   pip install SQLAlchemy==2.0.23
   ```

2. Create a new Python file called `inclass_practice.py` in your working directory

3. Copy the model definitions from the lesson materials into your file

## Assignment Structure
- **Assignment 1**: Building Tables with Relationships - Part 1 Recap
- **Assignment 2**: Basic CRUD Operations - Part 2 Practice
- **Assignment 3**: Advanced CRUD with Relationships - Part 3 Practice

---

## Assignment 1: Building Tables with Relationships

### Learning Objectives
- Set up declarative mapping with relationships
- Create one-to-many and many-to-many relationships
- Understand relationship configurations

### Tasks

#### Task 1.1: Set Up Basic Models
Create the User and Post models with one-to-many relationship:

```python
from sqlalchemy import create_engine, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker, Mapped, mapped_column, declarative_base

Base = declarative_base()

# TODO: Create User model with posts relationship
class User(Base):
    __tablename__ = 'users'
    
    # Your code here:

# TODO: Create Post model with author relationship
class Post(Base):
    __tablename__ = 'posts'
    
    # Your code here:

# TODO: Set up database and session
# Your code here:
```

**Expected Output:**
```
Database tables created successfully
Session ready for use
```

#### Task 1.2: Add Many-to-Many Relationship
Extend the models to include roles:

```python
# TODO: Create association table for user_roles
# Your code here:

# TODO: Create Role model
class Role(Base):
    __tablename__ = 'roles'
    
    # Your code here:

# TODO: Update User model to include roles relationship
# Your code here:

# TODO: Recreate tables with new models
# Your code here:
```

**Expected Output:**
```
Updated database schema with roles table
All relationships configured correctly
```

---

## Assignment 2: Basic CRUD Operations

### Learning Objectives
- Perform create, read, update, and delete operations
- Use session management properly
- Handle basic queries and filtering

### Tasks

#### Task 2.1: Create Operations
Create users, roles, and posts:

```python
# TODO: Create roles
roles_to_create = [
    {"name": "admin", "description": "Administrator"},
    {"name": "user", "description": "Regular user"}
]

# Your code here:

# TODO: Create users
users_to_create = [
    {"username": "alice_dev", "email": "alice@dev.com"},
    {"username": "bob_tester", "email": "bob@test.com"}
]

# Your code here:

# TODO: Assign roles to users
# Your code here:

# TODO: Create posts for users
# Your code here:
```

**Expected Output:**
```
Created 2 roles, 2 users, and 3 posts
Roles assigned to users successfully
```

#### Task 2.2: Read Operations
Query and display data:

```python
# TODO: Display all users with their roles
# Your code here:

# TODO: Display all posts with author information
# Your code here:

# TODO: Find users with admin role
# Your code here:
```

**Expected Output:**
```
Users with roles:
- alice_dev: [admin, user]
- bob_tester: [user]

Posts with authors:
- "Getting Started with Python" by alice_dev
- "Database Design" by alice_dev
- "Testing Best Practices" by bob_tester

Admin users: alice_dev
```

#### Task 2.3: Update and Delete Operations
Modify and remove data:

```python
# TODO: Update alice_dev's email
# Your code here:

# TODO: Remove user role from alice_dev
# Your code here:

# TODO: Delete bob_tester's posts
# Your code here:

# TODO: Verify changes
# Your code here:
```

**Expected Output:**
```
Updated alice_dev's email
Removed user role from alice_dev
Deleted bob_tester's posts
Verification complete
```

---

## Assignment 3: Advanced CRUD with Relationships

### Learning Objectives
- Perform complex queries with joins
- Handle relationship loading strategies
- Implement cascade operations

### Tasks

#### Task 3.1: Complex Queries
Query data with multiple relationships:

```python
# TODO: Query users with their post counts
# Your code here:

# TODO: Find posts by users with admin role
# Your code here:

# TODO: Query users who have no posts
# Your code here:
```

**Expected Output:**
```
User post counts:
- alice_dev: 2 posts
- bob_tester: 0 posts

Posts by admin users:
- Getting Started with Python
- Database Design

Users with no posts: bob_tester
```

#### Task 3.2: Relationship Management
Test cascade operations and relationship updates:

```python
# TODO: Create a new user with posts and comments
# Your code here:

# TODO: Test cascade delete (delete user and verify posts/comments are deleted)
# Your code here:

# TODO: Bulk update user emails
# Your code here:
```

**Expected Output:**
```
Created user with related data
Cascade delete test successful
Bulk update completed
```

#### Task 3.3: Session Management
Implement proper session handling:

```python
# TODO: Create a context manager for session handling
from contextlib import contextmanager

@contextmanager
def session_scope():
    """Context manager for automatic session handling"""
    # Your code here:

# TODO: Test the context manager
# Your code here:
```

**Expected Output:**
```
Context manager created successfully
Session management test passed
```

---

## Integration with Lesson Guide

### Part 1 Integration (Assignment 1)
- **Declarative Mapping**: Students set up Base and models
- **One-to-Many**: User-Post relationship implementation
- **Many-to-Many**: User-Role relationship with association table

### Part 2 Integration (Assignment 2)
- **Create Operations**: Students create users, roles, and posts
- **Read Operations**: Query with relationships and filtering
- **Update/Delete**: Modify data and test cascade behavior

### Part 3 Integration (Assignment 3)
- **Complex Queries**: Joins, aggregations, and subqueries
- **Relationship Management**: Cascade operations and bulk updates
- **Session Management**: Context managers and error handling

## Submission Guidelines

1. **Complete assignments during the lesson** as the instructor covers each part
2. **Test your code** after each task to ensure it works
3. **Ask questions** if you encounter issues
4. **Be prepared to share** your solutions with the class

## Assessment Criteria

- **Participation**: Active engagement during the lesson
- **Code Quality**: Clean, readable, and well-commented code
- **Understanding**: Demonstrates comprehension of concepts as they're taught
- **Problem Solving**: Ability to troubleshoot and fix issues
- **Collaboration**: Willingness to help peers and ask for help

## Resources

- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [SQLAlchemy ORM Tutorial](https://docs.sqlalchemy.org/en/14/orm/tutorial.html)
- [SQLAlchemy Relationship Loading](https://docs.sqlalchemy.org/en/14/orm/loading_relationships.html)

---

**Follow along with the instructor and complete each assignment as the concepts are covered in the lesson!** 