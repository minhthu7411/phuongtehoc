#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify chapter_1_complete.json structure and content"""

import json
import sys

def verify_json(filename='chapter_1_complete.json'):
    """Verify JSON file structure"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print("✅ JSON file is valid!")
        print(f"\n📊 Statistics:")
        print(f"  Chapter: {data['chapter']}")
        print(f"  Chapter Title: {data['chapter_title']}")
        print(f"  Number of Lessons: {len(data['lessons'])}")
        
        total_sections = 0
        total_mcq = 0
        total_flashcards = 0
        total_cases = 0
        
        for i, lesson in enumerate(data['lessons'], 1):
            sections = len(lesson['sections'])
            mcq_count = sum(len(s['mcq']) for s in lesson['sections'])
            flashcard_count = sum(len(s['flashcards']) for s in lesson['sections'])
            case_count = len(lesson.get('clinical_cases', []))
            
            total_sections += sections
            total_mcq += mcq_count
            total_flashcards += flashcard_count
            total_cases += case_count
            
            print(f"\n  Bài {lesson['lesson_number']}: {lesson['title']}")
            print(f"    - Sections: {sections}")
            print(f"    - MCQ: {mcq_count}")
            print(f"    - Flashcards: {flashcard_count}")
            print(f"    - Clinical Cases: {case_count}")
        
        print(f"\n📈 TOTAL:")
        print(f"  Sections: {total_sections}")
        print(f"  MCQ: {total_mcq}")
        print(f"  Flashcards: {total_flashcards}")
        print(f"  Clinical Cases: {total_cases}")
        
        # Verify structure
        print(f"\n🔍 Structure Validation:")
        errors = []
        
        for lesson in data['lessons']:
            if 'id' not in lesson:
                errors.append(f"Lesson {lesson.get('lesson_number')} missing 'id'")
            if 'title' not in lesson:
                errors.append(f"Lesson {lesson.get('lesson_number')} missing 'title'")
            
            for section in lesson['sections']:
                if 'number' not in section:
                    errors.append(f"Section in lesson {lesson['lesson_number']} missing 'number'")
                if 'title' not in section:
                    errors.append(f"Section {section.get('number')} missing 'title'")
                if 'content' not in section:
                    errors.append(f"Section {section.get('number')} missing 'content'")
                if 'mcq' not in section:
                    errors.append(f"Section {section.get('number')} missing 'mcq'")
                if 'flashcards' not in section:
                    errors.append(f"Section {section.get('number')} missing 'flashcards'")
                
                # Check MCQ structure
                for mcq in section.get('mcq', []):
                    if 'question' not in mcq:
                        errors.append(f"MCQ in section {section.get('number')} missing 'question'")
                    if 'options' not in mcq or len(mcq.get('options', [])) != 4:
                        errors.append(f"MCQ in section {section.get('number')} invalid 'options'")
                    if 'correct' not in mcq:
                        errors.append(f"MCQ in section {section.get('number')} missing 'correct'")
                    if 'explanation' not in mcq:
                        errors.append(f"MCQ in section {section.get('number')} missing 'explanation'")
                    if 'bloom_level' not in mcq:
                        errors.append(f"MCQ in section {section.get('number')} missing 'bloom_level'")
                
                # Check Flashcard structure
                for card in section.get('flashcards', []):
                    if 'front' not in card:
                        errors.append(f"Flashcard in section {section.get('number')} missing 'front'")
                    if 'back' not in card:
                        errors.append(f"Flashcard in section {section.get('number')} missing 'back'")
            
            # Check clinical cases
            for case in lesson.get('clinical_cases', []):
                if 'case_title' not in case:
                    errors.append(f"Case in lesson {lesson['lesson_number']} missing 'case_title'")
                if 'scenario' not in case:
                    errors.append(f"Case in lesson {lesson['lesson_number']} missing 'scenario'")
                if 'question' not in case:
                    errors.append(f"Case in lesson {lesson['lesson_number']} missing 'question'")
                if 'answer' not in case:
                    errors.append(f"Case in lesson {lesson['lesson_number']} missing 'answer'")
        
        if errors:
            print(f"  ❌ Found {len(errors)} errors:")
            for error in errors[:10]:  # Show first 10 errors
                print(f"    - {error}")
            return False
        else:
            print(f"  ✅ All structure checks passed!")
            return True
            
    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing error: {e}")
        return False
    except FileNotFoundError:
        print(f"❌ File not found: chapter_1_complete.json")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == '__main__':
    import sys
    filename = sys.argv[1] if len(sys.argv) > 1 else 'chapter_1_complete.json'
    success = verify_json(filename)
    sys.exit(0 if success else 1)
