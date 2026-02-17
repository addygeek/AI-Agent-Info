# API Specification

## 1. Plan Management

### Create Learning Plan
**POST** `/api/v1/plans`

Creates a new learning plan based on the user's goal and constraints.

**Request Body:**
```json
{
  "user_id": "string (uuid)",
  "goal": "string",
  "timeline_days": "integer",
  "daily_hours": "float",
  "preferences": {
    "difficulty": "learner|intermediate|expert",
    "learning_style": "visual|text|interactive"
  }
}
```

**Response:**
```json
{
  "plan_id": "string (uuid)",
  "status": "created",
  "modules": [
    {
      "id": "string (uuid)",
      "title": "string",
      "estimated_hours": "float"
    }
  ]
}
```

### Get Learning Plan
**GET** `/api/v1/plans/{plan_id}`

Retrieves the details of a specific learning plan.

**Response:**
```json
{
  "plan_id": "string (uuid)",
  "goal": "string",
  "progress": "float (percentage)",
  "current_module": {
    "id": "string (uuid)",
    "title": "string"
  },
  "schedule": [
    {
      "date": "YYYY-MM-DD",
      "tasks": ["string"]
    }
  ]
}
```

## 2. Schedule & Feedback

### Get Today's Schedule
**GET** `/api/v1/plans/{plan_id}/schedule/today`

Returns the tasks scheduled for the current day.

**Response:**
```json
{
  "date": "YYYY-MM-DD",
  "available_hours": "float",
  "tasks": [
    {
      "id": "string (uuid)",
      "title": "string",
      "estimated_time": "float",
      "resources": [
        {
          "title": "string",
          "url": "string"
        }
      ]
    }
  ]
}
```

### Submit Feedback & Progress
**POST** `/api/v1/plans/{plan_id}/feedback`

Submits progress on tasks and provides feedback to the agent for plan adaptation.

**Request Body:**
```json
{
  "date": "YYYY-MM-DD",
  "completed_tasks": ["uuid1", "uuid2"],
  "missed_tasks": ["uuid3"],
  "feedback": {
    "difficulty_rating": "1-5",
    "comments": "string"
  }
}
```

**Response:**
```json
{
  "status": "updated",
  "plan_revised": "boolean",
  "message": "Plan adapted based on feedback. 2 tasks rescheduled."
}
```

## 3. User Context

### Get User Profile
**GET** `/api/v1/users/{user_id}`

Retrieves user preferences and learning history.

**Response:**
```json
{
  "id": "string (uuid)",
  "name": "string",
  "total_learning_hours": "float",
  "completed_plans": "integer"
}
```
