# API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
Currently, no authentication is required. For production, add JWT/API keys.

## Response Format
All responses are JSON.

### Success Response
```json
{
  "id": "uuid",
  "name": "workflow name",
  ...
}
```

### Error Response
```json
{
  "detail": "Error message"
}
```

## Endpoints

### Workflows

#### Create Workflow
```
POST /workflows/
```

Request:
```json
{
  "name": "My Workflow",
  "description": "Optional description"
}
```

Response: `201 Created`
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "My Workflow",
  "description": "Optional description",
  "is_active": true,
  "created_at": "2024-01-17T10:00:00",
  "updated_at": "2024-01-17T10:00:00"
}
```

#### List Workflows
```
GET /workflows/
```

Response: `200 OK`
```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "name": "My Workflow",
    "description": "Optional description",
    "is_active": true,
    "created_at": "2024-01-17T10:00:00",
    "updated_at": "2024-01-17T10:00:00"
  }
]
```

#### Get Workflow Detail
```
GET /workflows/{workflow_id}
```

Response: `200 OK`
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "My Workflow",
  "description": "Optional description",
  "is_active": true,
  "created_at": "2024-01-17T10:00:00",
  "updated_at": "2024-01-17T10:00:00",
  "nodes": [
    {
      "id": "223e4567-e89b-12d3-a456-426614174000",
      "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
      "type": "question",
      "content": "What is your price?",
      "ui_x": 100.0,
      "ui_y": 100.0,
      "created_at": "2024-01-17T10:00:00",
      "updated_at": "2024-01-17T10:00:00"
    }
  ],
  "edges": [
    {
      "id": "323e4567-e89b-12d3-a456-426614174000",
      "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
      "question_node_id": "223e4567-e89b-12d3-a456-426614174000",
      "answer_node_id": "323e4567-e89b-12d3-a456-426614174000",
      "created_at": "2024-01-17T10:00:00"
    }
  ]
}
```

#### Update Workflow
```
PATCH /workflows/{workflow_id}
```

Request:
```json
{
  "name": "Updated Name",
  "description": "Updated description",
  "is_active": false
}
```

Response: `200 OK`

#### Delete Workflow
```
DELETE /workflows/{workflow_id}
```

Response: `204 No Content`

---

### Nodes

#### Create Node
```
POST /nodes/
```

Request:
```json
{
  "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
  "type": "question",
  "content": "What is your price?",
  "ui_x": 100.0,
  "ui_y": 100.0
}
```

Response: `201 Created`
```json
{
  "id": "223e4567-e89b-12d3-a456-426614174000",
  "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
  "type": "question",
  "content": "What is your price?",
  "ui_x": 100.0,
  "ui_y": 100.0,
  "created_at": "2024-01-17T10:00:00",
  "updated_at": "2024-01-17T10:00:00"
}
```

Validation:
- `type` must be "question" or "answer"
- `content` is required
- `workflow_id` must exist

#### Update Node
```
PATCH /nodes/{node_id}
```

Request:
```json
{
  "content": "Updated content",
  "ui_x": 150.0,
  "ui_y": 150.0
}
```

Response: `200 OK`

#### Delete Node
```
DELETE /nodes/{node_id}
```

Response: `204 No Content`

**Note:** Deleting a node cascades and deletes associated edges.

---

### Edges

#### Create Edge (Link Question to Answer)
```
POST /edges/
```

Request:
```json
{
  "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
  "question_node_id": "223e4567-e89b-12d3-a456-426614174000",
  "answer_node_id": "323e4567-e89b-12d3-a456-426614174000"
}
```

Response: `201 Created`
```json
{
  "id": "423e4567-e89b-12d3-a456-426614174000",
  "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
  "question_node_id": "223e4567-e89b-12d3-a456-426614174000",
  "answer_node_id": "323e4567-e89b-12d3-a456-426614174000",
  "created_at": "2024-01-17T10:00:00"
}
```

Validation:
- Both nodes must exist in the workflow
- Question node can only have one answer (1:1 constraint)

#### Delete Edge
```
DELETE /edges/{edge_id}
```

Response: `204 No Content`

---

### Chatbot

#### Ask Question
```
POST /chatbot/ask
```

Request:
```json
{
  "workflow_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_question": "What is your price?"
}
```

Response: `200 OK`
```json
{
  "answer": "Our pricing is $99 per month.",
  "found": true
}
```

If not found:
```json
{
  "answer": "I don't have idea about it",
  "found": false
}
```

**Logic:**
- Exact match on question content (case-sensitive)
- If match found, returns linked answer via edge
- If no match, returns default message with `found: false`

---

## Error Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |
| 500 | Internal Server Error |

## Rate Limiting
Not currently implemented. For production, add rate limiting.

## CORS
CORS is enabled for `http://localhost:3000` by default. Modify `CORS_ORIGINS` in `config.py` for production.

## Interactive Documentation
Visit `http://localhost:8000/docs` for interactive Swagger UI documentation.
