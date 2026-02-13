from models import User, Filter, Answer
from typing import List, Dict, Optional
import re


class FilterEngine:
    """Engine for filtering and scoring candidates"""
    
    @staticmethod
    def match_filter(answer_value: str, operator: str, filter_value: str, question_type: str) -> bool:
        """Check if answer matches filter criteria"""
        try:
            if question_type == 'number':
                # Robust numeric parsing: accept values like "100", "100$", "$100", "1,000.50"
                def _parse_number(value: Optional[str]) -> Optional[float]:
                    if value is None:
                        return None
                    if isinstance(value, (int, float)):
                        return float(value)
                    s = str(value).strip()
                    # find first occurrence of a number (with optional decimal and sign)
                    m = re.search(r"-?\d+[\d,]*\.?\d*", s)
                    if not m:
                        return None
                    num_str = m.group(0)
                    # remove thousands separators
                    num_str = num_str.replace(',', '')
                    try:
                        return float(num_str)
                    except ValueError:
                        return None

                answer_num = _parse_number(answer_value)
                filter_num = _parse_number(filter_value)

                if answer_num is None or filter_num is None:
                    return False

                if operator == '=':
                    return answer_num == filter_num
                elif operator == '!=':
                    return answer_num != filter_num
                elif operator == '>':
                    return answer_num > filter_num
                elif operator == '<':
                    return answer_num < filter_num
                elif operator == '>=':
                    return answer_num >= filter_num
                elif operator == '<=':
                    return answer_num <= filter_num
            
            else:
                # Text comparison
                answer_lower = answer_value.lower()
                filter_lower = filter_value.lower()
                
                if operator == '=':
                    return answer_lower == filter_lower
                elif operator == '!=':
                    return answer_lower != filter_lower
                elif operator == 'contains':
                    return filter_lower in answer_lower
                elif operator == 'in':
                    # Check if answer is in comma-separated list
                    filter_items = [item.strip().lower() for item in filter_lower.split(',')]
                    return answer_lower in filter_items
        
        except (ValueError, TypeError):
            return False
        
        return False
    
    @staticmethod
    async def apply_filters(category_id: int) -> List[Dict]:
        """Apply filters to all candidates in category"""
        # Get all completed users in category
        users = await User.get_by_category(category_id, completed_only=True)
        
        # Get all filters for category
        filters = await Filter.get_by_category(category_id)
        
        if not filters:
            # No filters, return all users with score 0
            results = []
            for user in users:
                user_dict = dict(user)
                user_dict['total_score'] = 0
                user_dict['is_valid'] = True
                results.append(user_dict)
            return results
        
        # Process each user
        results = []
        
        for user in users:
            user_id = user['id']
            total_score = 0
            is_valid = True
            
            # Get all user answers
            user_answers = await Answer.get_user_answers(user_id)
            answer_map = {ans['question_id']: ans['answer'] for ans in user_answers}
            
            # Apply each filter
            for filter_rule in filters:
                question_id = filter_rule['question_id']
                answer_value = answer_map.get(question_id, '')
                
                if not answer_value:
                    # No answer provided
                    if filter_rule['is_required']:
                        is_valid = False
                        break
                    continue
                
                # Check if answer matches filter
                matches = FilterEngine.match_filter(
                    answer_value,
                    filter_rule['operator'],
                    filter_rule['value'],
                    filter_rule['question_type']
                )
                
                if matches:
                    # Add score
                    total_score += filter_rule['score']
                else:
                    # Doesn't match
                    if filter_rule['is_required']:
                        # Hard filter - user is invalid
                        is_valid = False
                        break
            
            if is_valid:
                # Update user score in database
                await User.update_score(user_id, total_score)
                
                user_dict = dict(user)
                user_dict['total_score'] = total_score
                user_dict['is_valid'] = True
                results.append(user_dict)
        
        # Sort by score (highest first)
        results.sort(key=lambda x: x['total_score'], reverse=True)
        
        return results
    
    @staticmethod
    async def get_candidates_with_answers(category_id: int) -> List[Dict]:
        """Get filtered candidates with their answers"""
        candidates = await FilterEngine.apply_filters(category_id)
        
        # Add answers to each candidate
        for candidate in candidates:
            candidate['answers'] = await Answer.get_user_answers(candidate['id'])
        
        return candidates
