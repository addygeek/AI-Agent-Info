# System Design Document

## 1. Introduction

The Adaptive AI Learning Planner is designed to solve the problem of unstructured self-learning. It leverages Agentic AI to decompose goals, estimate effort, and create dynamic schedules that adapt to user progress.

## 2. Problem Statement

Users often struggle with:
*   Breaking large learning goals into manageable steps.
*   Selecting the right learning materials from the vast amount of content available.
*   Creating realistic schedules that fit their personal constraints.
*   Staying consistent and adapting plans after disruptions or missed days.

## 3. Goals

### Primary Goals
*   **Automated Planning**: Convert a high-level learning goal into structured learning units.
*   **Dynamic Scheduling**: Generate a realistic, day-wise study schedule.
*   **Adaptability**: Adapt the schedule based on user feedback and progress.
*   **Context Awareness**: Preserve learning history and preferences for personalized experiences.

### Secondary Goals
*   Improve learning consistency through structured guidance.
*   Reduce planning effort for users.
*   Provide personalized recommendations for learning resources.

## 4. System Requirements

### 4.1. Functional Requirements
1.  **Goal Input**: The system must accept learning goals, timelines, daily time constraints, and user preferences.
2.  **Task Decomposition**: The system must break goals into modules, subtopics, and milestones.
3.  **Knowledge Retrieval**: The system must retrieve relevant topic structures and curated learning resources.
4.  **Effort Estimation**: The system must estimate time per topic and detect prerequisite gaps.
5.  **Schedule Generation**: The system must build a day-wise study plan considering constraints.
6.  **Feasibility Evaluation**: The system must validate the schedule's realism.
7.  **Feedback Handling**: The system must accept user feedback on progress and difficulty.
8.  **Plan Revision**: The system must recalculate and adjust the plan based on feedback.
9.  **Memory & Context**: The system must store user history and preferences.

### 4.2. Non-Functional Requirements
1.  **Performance**: Plan generation should take under 5 seconds.
2.  **Scalability**: Support multiple concurrent users.
3.  **Reliability**: Maintain consistent learning plans across sessions.
4.  **Security**: Secure storage of user data and preferences.

## 5. High-Level Design

The system follows a microservices-based or modular monolith architecture, centered around the **Agent Orchestrator**.

### Key Flows
-   **Onboarding**: User provides initial goal -> Agent creates initial plan.
-   **Daily Check-in**: User reports progress -> Agent updates plan/schedule.
-   **Learning**: Agent retrieves content -> User studies.

## 6. Data Model (Conceptual)

### User Profile
-   `id`: UUID
-   `name`: String
-   `preferences`: JSON (Learning style, difficulty preference)
-   `constraints`: JSON (Daily hours, black-out dates)

### Learning Plan
-   `id`: UUID
-   `user_id`: UUID
-   `goal`: String
-   `start_date`: Date
-   `target_date`: Date
-   `status`: Enum (Active, Completed, Paused)

### Module
-   `id`: UUID
-   `plan_id`: UUID
-   `title`: String
-   `topics`: List[Topic]
-   `estimated_hours`: Float
-   `status`: Enum (Pending, In Progress, Completed)

### Schedule
-   `id`: UUID
-   `plan_id`: UUID
-   `events`: List[Event] (Date, Topic, Duration)

## 7. Interfaces

-   **User Interface**: Web or Mobile application for interaction.
-   **Admin Interface**: For managing curated content and monitoring system health.
-   **API Layer**: RESTful APIs for client-server communication.
