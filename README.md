# Mini Database Engine

A lightweight database engine built from scratch without using SQL or
external database libraries.

## Features
- Custom table storage
- Schema definition
- Insert & select operations
- File-based persistence

## How it Works
- Each table is stored as a file
- First line defines schema
- Rows are appended sequentially
- Manual query execution (no SQL)

## Run
```bash
cd MiniDB
python cli.py
