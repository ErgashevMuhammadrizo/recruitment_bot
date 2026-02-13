import aiosqlite
import config


class Database:
    def __init__(self, db_path: str = config.DATABASE_PATH):
        self.db_path = db_path
        self.connection = None

    async def connect(self):
        """Connect to database"""
        self.connection = await aiosqlite.connect(self.db_path)
        self.connection.row_factory = aiosqlite.Row
        await self.create_tables()
        await self.init_default_data()

    async def close(self):
        """Close database connection"""
        if self.connection:
            await self.connection.close()

    async def create_tables(self):
        """Create all database tables"""
        async with self.connection.cursor() as cursor:
            # Users table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id BIGINT UNIQUE NOT NULL,
                    category_id INTEGER,
                    first_name TEXT,
                    last_name TEXT,
                    phone TEXT,
                    is_completed BOOLEAN DEFAULT 0,
                    total_score INTEGER DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories(id)
                )
            ''')

            # Categories table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    is_active BOOLEAN DEFAULT 1,
                    is_default BOOLEAN DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            # Questions table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS questions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    text TEXT NOT NULL,
                    type TEXT NOT NULL,
                    required BOOLEAN DEFAULT 1,
                    is_global BOOLEAN DEFAULT 0,
                    category_id INTEGER,
                    "order" INTEGER DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories(id)
                )
            ''')

            # Question options table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS question_options (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question_id INTEGER NOT NULL,
                    option_text TEXT NOT NULL,
                    FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
                )
            ''')

            # Answers table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS answers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    question_id INTEGER NOT NULL,
                    answer TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
                )
            ''')

            # Filters table
            await cursor.execute('''
                CREATE TABLE IF NOT EXISTS filters (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_id INTEGER NOT NULL,
                    question_id INTEGER NOT NULL,
                    operator TEXT NOT NULL,
                    value TEXT NOT NULL,
                    score INTEGER DEFAULT 0,
                    is_required BOOLEAN DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE,
                    FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
                )
            ''')

            await self.connection.commit()

    async def init_default_data(self):
        """Initialize default categories and questions"""
        async with self.connection.cursor() as cursor:
            # Check if data already exists
            await cursor.execute('SELECT COUNT(*) as count FROM categories')
            row = await cursor.fetchone()
            
            if row['count'] > 0:
                return  # Data already initialized

            # Insert default categories
            for category in config.DEFAULT_CATEGORIES:
                await cursor.execute('''
                    INSERT INTO categories (name, is_active, is_default)
                    VALUES (?, ?, ?)
                ''', (category['name'], category['is_active'], category['is_default']))

            # Insert global questions
            for question in config.DEFAULT_QUESTIONS:
                await cursor.execute('''
                    INSERT INTO questions (text, type, required, is_global, category_id, "order")
                    VALUES (?, ?, ?, ?, NULL, ?)
                ''', (question['text'], question['type'], question['required'], 
                      question['is_global'], question['order']))
                # insert options if provided
                q_id = cursor.lastrowid
                if question.get('options'):
                    for opt in question['options']:
                        await cursor.execute('''
                            INSERT INTO question_options (question_id, option_text)
                            VALUES (?, ?)
                        ''', (q_id, opt))

            # Get category IDs
            await cursor.execute('SELECT id, name FROM categories')
            categories = await cursor.fetchall()
            category_map = {row['name']: row['id'] for row in categories}

            # Insert SMM questions
            if 'SMM' in category_map:
                for question in config.DEFAULT_SMM_QUESTIONS:
                    await cursor.execute('''
                        INSERT INTO questions (text, type, required, is_global, category_id, "order")
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (question['text'], question['type'], question['required'],
                          question['is_global'], category_map['SMM'], question['order']))
                    q_id = cursor.lastrowid
                    if question.get('options'):
                        for opt in question['options']:
                            await cursor.execute('''
                                INSERT INTO question_options (question_id, option_text)
                                VALUES (?, ?)
                            ''', (q_id, opt))

            # Insert Dastavchik questions
            if 'Dastavchik' in category_map:
                for question in config.DEFAULT_DASTAVCHIK_QUESTIONS:
                    await cursor.execute('''
                        INSERT INTO questions (text, type, required, is_global, category_id, "order")
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (question['text'], question['type'], question['required'],
                          question['is_global'], category_map['Dastavchik'], question['order']))
                    q_id = cursor.lastrowid
                    if question.get('options'):
                        for opt in question['options']:
                            await cursor.execute('''
                                INSERT INTO question_options (question_id, option_text)
                                VALUES (?, ?)
                            ''', (q_id, opt))

            # Insert Administrator questions
            if 'Administrator' in category_map:
                for question in config.DEFAULT_ADMIN_QUESTIONS:
                    await cursor.execute('''
                        INSERT INTO questions (text, type, required, is_global, category_id, "order")
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (question['text'], question['type'], question['required'],
                          question['is_global'], category_map['Administrator'], question['order']))
                    q_id = cursor.lastrowid
                    if question.get('options'):
                        for opt in question['options']:
                            await cursor.execute('''
                                INSERT INTO question_options (question_id, option_text)
                                VALUES (?, ?)
                            ''', (q_id, opt))

            await self.connection.commit()

    async def execute(self, query: str, params: tuple = ()):
        """Execute a query"""
        async with self.connection.cursor() as cursor:
            await cursor.execute(query, params)
            await self.connection.commit()
            return cursor.lastrowid

    async def fetchone(self, query: str, params: tuple = ()):
        """Fetch one row"""
        async with self.connection.cursor() as cursor:
            await cursor.execute(query, params)
            return await cursor.fetchone()

    async def fetchall(self, query: str, params: tuple = ()):
        """Fetch all rows"""
        async with self.connection.cursor() as cursor:
            await cursor.execute(query, params)
            return await cursor.fetchall()


# Global database instance
db = Database()
