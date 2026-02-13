from database import db
from typing import Optional, List


class User:
    """User model"""
    
    @staticmethod
    async def create(telegram_id: int) -> int:
        """Create new user"""
        query = '''
            INSERT INTO users (telegram_id)
            VALUES (?)
        '''
        return await db.execute(query, (telegram_id,))

    @staticmethod
    async def get_by_telegram_id(telegram_id: int):
        """Get user by telegram ID"""
        query = 'SELECT * FROM users WHERE telegram_id = ?'
        return await db.fetchone(query, (telegram_id,))

    @staticmethod
    async def get_by_id(user_id: int):
        """Get user by ID"""
        query = 'SELECT * FROM users WHERE id = ?'
        return await db.fetchone(query, (user_id,))

    @staticmethod
    async def update_category(telegram_id: int, category_id: int):
        """Update user category"""
        query = 'UPDATE users SET category_id = ? WHERE telegram_id = ?'
        await db.execute(query, (category_id, telegram_id))

    @staticmethod
    async def update_profile(telegram_id: int, first_name: str, last_name: str, phone: str):
        """Update user profile"""
        query = '''
            UPDATE users 
            SET first_name = ?, last_name = ?, phone = ?
            WHERE telegram_id = ?
        '''
        await db.execute(query, (first_name, last_name, phone, telegram_id))

    @staticmethod
    async def set_completed(telegram_id: int):
        """Set user as completed"""
        query = 'UPDATE users SET is_completed = 1 WHERE telegram_id = ?'
        await db.execute(query, (telegram_id,))

    @staticmethod
    async def update_score(user_id: int, score: int):
        """Update user total score"""
        query = 'UPDATE users SET total_score = ? WHERE id = ?'
        await db.execute(query, (score, user_id))

    @staticmethod
    async def get_by_category(category_id: int, completed_only: bool = True):
        """Get all users by category"""
        if completed_only:
            query = '''
                SELECT * FROM users 
                WHERE category_id = ? AND is_completed = 1
                ORDER BY total_score DESC, created_at DESC
            '''
        else:
            query = '''
                SELECT * FROM users 
                WHERE category_id = ?
                ORDER BY created_at DESC
            '''
        return await db.fetchall(query, (category_id,))


class Category:
    """Category model"""
    
    @staticmethod
    async def get_all_active():
        """Get all active categories"""
        query = 'SELECT * FROM categories WHERE is_active = 1 ORDER BY name'
        return await db.fetchall(query)

    @staticmethod
    async def get_by_id(category_id: int):
        """Get category by ID"""
        query = 'SELECT * FROM categories WHERE id = ?'
        return await db.fetchone(query, (category_id,))

    @staticmethod
    async def get_by_name(name: str):
        """Get category by name"""
        query = 'SELECT * FROM categories WHERE name = ?'
        return await db.fetchone(query, (name,))

    @staticmethod
    async def create(name: str) -> int:
        """Create new category"""
        query = '''
            INSERT INTO categories (name, is_active, is_default)
            VALUES (?, 1, 0)
        '''
        return await db.execute(query, (name,))

    @staticmethod
    async def toggle_active(category_id: int):
        """Toggle category active status"""
        query = '''
            UPDATE categories 
            SET is_active = CASE WHEN is_active = 1 THEN 0 ELSE 1 END
            WHERE id = ?
        '''
        await db.execute(query, (category_id,))

    @staticmethod
    async def delete(category_id: int):
        """Delete category (only non-default)"""
        query = 'DELETE FROM categories WHERE id = ? AND is_default = 0'
        await db.execute(query, (category_id,))

    @staticmethod
    async def get_all():
        """Get all categories"""
        query = 'SELECT * FROM categories ORDER BY name'
        return await db.fetchall(query)


class Question:
    """Question model"""
    
    @staticmethod
    async def get_for_category(category_id: int):
        """Get all questions for category (global + category specific)"""
        query = '''
            SELECT * FROM questions 
            WHERE (is_global = 1 OR category_id = ?)
            ORDER BY "order", id
        '''
        return await db.fetchall(query, (category_id,))

    @staticmethod
    async def get_by_id(question_id: int):
        """Get question by ID"""
        query = 'SELECT * FROM questions WHERE id = ?'
        return await db.fetchone(query, (question_id,))

    @staticmethod
    async def create(text: str, q_type: str, required: bool, is_global: bool, 
                    category_id: Optional[int], order: int) -> int:
        """Create new question"""
        query = '''
            INSERT INTO questions (text, type, required, is_global, category_id, "order")
            VALUES (?, ?, ?, ?, ?, ?)
        '''
        return await db.execute(query, (text, q_type, required, is_global, category_id, order))

    @staticmethod
    async def delete(question_id: int):
        """Delete question (only non-global)"""
        query = 'DELETE FROM questions WHERE id = ? AND is_global = 0'
        await db.execute(query, (question_id,))

    @staticmethod
    async def add_option(question_id: int, option_text: str) -> int:
        """Add option for a choice question"""
        query = '''
            INSERT INTO question_options (question_id, option_text)
            VALUES (?, ?)
        '''
        return await db.execute(query, (question_id, option_text))

    @staticmethod
    async def get_options(question_id: int):
        """Get all options for a question"""
        query = 'SELECT * FROM question_options WHERE question_id = ? ORDER BY id'
        return await db.fetchall(query, (question_id,))

    @staticmethod
    async def get_option_by_id(option_id: int):
        """Get single option by id"""
        query = 'SELECT * FROM question_options WHERE id = ?'
        return await db.fetchone(query, (option_id,))

    @staticmethod
    async def get_all_by_category(category_id: Optional[int] = None):
        """Get all questions by category"""
        if category_id:
            query = '''
                SELECT * FROM questions 
                WHERE category_id = ?
                ORDER BY "order", id
            '''
            return await db.fetchall(query, (category_id,))
        else:
            query = '''
                SELECT * FROM questions 
                WHERE is_global = 1
                ORDER BY "order", id
            '''
            return await db.fetchall(query)


class Answer:
    """Answer model"""
    
    @staticmethod
    async def create(user_id: int, question_id: int, answer: str):
        """Create or update answer"""
        # Check if answer exists
        check_query = '''
            SELECT id FROM answers 
            WHERE user_id = ? AND question_id = ?
        '''
        existing = await db.fetchone(check_query, (user_id, question_id))
        
        if existing:
            # Update existing answer
            update_query = '''
                UPDATE answers 
                SET answer = ?
                WHERE user_id = ? AND question_id = ?
            '''
            await db.execute(update_query, (answer, user_id, question_id))
        else:
            # Create new answer
            insert_query = '''
                INSERT INTO answers (user_id, question_id, answer)
                VALUES (?, ?, ?)
            '''
            await db.execute(insert_query, (user_id, question_id, answer))

    @staticmethod
    async def get_user_answers(user_id: int):
        """Get all answers for user"""
        query = '''
            SELECT a.*, q.text as question_text, q.type as question_type
            FROM answers a
            JOIN questions q ON a.question_id = q.id
            WHERE a.user_id = ?
            ORDER BY q."order", q.id
        '''
        return await db.fetchall(query, (user_id,))

    @staticmethod
    async def get_answer(user_id: int, question_id: int):
        """Get specific answer"""
        query = '''
            SELECT * FROM answers 
            WHERE user_id = ? AND question_id = ?
        '''
        return await db.fetchone(query, (user_id, question_id))


class Filter:
    """Filter model"""
    
    @staticmethod
    async def create(category_id: int, question_id: int, operator: str, 
                    value: str, score: int, is_required: bool) -> int:
        """Create new filter"""
        query = '''
            INSERT INTO filters (category_id, question_id, operator, value, score, is_required)
            VALUES (?, ?, ?, ?, ?, ?)
        '''
        return await db.execute(query, (category_id, question_id, operator, value, score, is_required))

    @staticmethod
    async def get_by_category(category_id: int):
        """Get all filters for category"""
        query = '''
            SELECT f.*, q.text as question_text, q.type as question_type
            FROM filters f
            JOIN questions q ON f.question_id = q.id
            WHERE f.category_id = ?
            ORDER BY f.id
        '''
        return await db.fetchall(query, (category_id,))

    @staticmethod
    async def delete(filter_id: int):
        """Delete filter"""
        query = 'DELETE FROM filters WHERE id = ?'
        await db.execute(query, (filter_id,))

    @staticmethod
    async def get_by_id(filter_id: int):
        """Get filter by ID"""
        query = 'SELECT * FROM filters WHERE id = ?'
        return await db.fetchone(query, (filter_id,))
