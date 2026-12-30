# Database schema

Dialect: sqlite

## public.books

| Column | Type | Nullable | Default | Identity | Description |
|---|---|---|---|---|---|
| id | INTEGER | false |  | false |  |
| title | TEXT | false |  | false |  |

Primary key: id


## public.loans

| Column | Type | Nullable | Default | Identity | Description |
|---|---|---|---|---|---|
| id | INTEGER | false |  | false |  |
| book\_id | INTEGER | false |  | false |  |
| member\_id | INTEGER | false |  | false |  |
| loan\_date | TEXT | false |  | false |  |

Primary key: id

- Foreign key: book\_id → public.books (id), delete no_action, update no_action
- Foreign key: member\_id → public.members (id), delete no_action, update no_action

## public.members

| Column | Type | Nullable | Default | Identity | Description |
|---|---|---|---|---|---|
| id | INTEGER | false |  | false |  |
| alias | TEXT | false |  | false |  |

Primary key: id


