# Database Schema

## Users Table
```sql
users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  name VARCHAR(255),
  password_hash VARCHAR(255) NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
)
```

## Tasks Table
```sql
tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  completed BOOLEAN DEFAULT FALSE,
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
)
```

## Indexes
- users.email: UNIQUE INDEX
- tasks.user_id: INDEX (for efficient user task lookups)
- tasks.completed: INDEX (for filtering by completion status)

## Constraints
- tasks.title length: 1-255 characters
- tasks.description length: 0-1000 characters
- tasks.user_id: Foreign key constraint with cascade delete
- users.email: Unique constraint

## Relationships
- One user to many tasks (one-to-many)
- When a user is deleted, all their tasks are automatically deleted (CASCADE)