#!/usr/bin/env python3
#Copyright Safety Questionnaire for Legal AI Training Data Collection
#Helps writers build AI datasets legally by documenting copyright assessments

# Import necessary Python tools
import json  # For saving/loading our log file
import os    # For clearing the screen
from datetime import datetime  # For timestamping entries


#Setup and User Interface (The Front Desk)
def clear_screen():
    #Clear the terminal screen for better readability
    # Works on both Windows (cls) and Mac/Linux (clear)
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    #Print a formatted header with borders
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60 + "\n")

def wait_for_enter():
    #Pause and wait for user to press Enter
    input("\nPress Enter to continue...")

#Question Functions (The Interviewers)
def question_own_work():
    #Ask if the user wrote the text themselves
    print("\nQuestion 1: Who wrote this text?")
    print("  a) I wrote it myself")
    print("  b) Someone else wrote it")
    
    while True:
        answer = input("\nYour answer (a/b): ").strip().lower()
        if answer in ['a', 'b']:
            return answer
        print("Please enter 'a' or 'b'")

def question_public_domain():
    #Check if content qualifies as public domain for AI fine-tuning
    print("\nQuestion 2: When was this text published?")
    print("  a) Before 1928 (public domain in US)")
    print("  b) 1928 or later")
    print("  c) Never published / I don't know")
    
    while True:
        answer = input("\nYour answer (a/b/c): ").strip().lower()
        if answer in ['a', 'b', 'c']:
            return answer
        print("Please enter 'a', 'b', or 'c'")

def question_permission_type():
    #Determine what permissions exist for legal AI training data collection
    print("\nQuestion 3: What kind of permission do you have?")
    print("  a) Written permission from the author")
    print("  b) Creative Commons license")
    print("  c) I commissioned this work (I paid for it)")
    print("  d) No permission / I don't know")
    
    while True:
        answer = input("\nYour answer (a/b/c/d): ").strip().lower()
        if answer in ['a', 'b', 'c', 'd']:
            return answer
        print("Please enter 'a', 'b', 'c', or 'd'")

def question_cc_license():
    #Verify Creative Commons AI training compatibility
    print("\nQuestion 4: Does the Creative Commons license allow:")
    print("  - Derivative works (required for AI training)?")
    print("  - Commercial use (if you plan to profit)?")
    print("\nCommon licenses:")
    print("  CC-BY: Yes to both ✓ (good for Creative Commons AI training)")
    print("  CC-BY-SA: Yes to both ✓ (acceptable)")
    print("  CC-BY-NC: No commercial use ✗")
    print("  CC-BY-ND: No derivatives ✗ (blocks AI training)")
    
    while True:
        answer = input("\nDoes your license allow both? (yes/no/unsure): ").strip().lower()
        if answer in ['yes', 'no', 'unsure']:
            return answer
        print("Please enter 'yes', 'no', or 'unsure'")

#Assessment Logic (The Analysts)
def assess_safety(responses):
    #Determine if the sample meets legal AI training data collection standards
    #Identifies potential AI training copyright issues
    
    # Rule 1: Own work is always safe for legal AI training data collection
    if responses['own_work'] == 'a':
        return {
            'safe': True,
            'status': 'green',
            'reason': 'Original work - you own the copyright',
            'recommendation': 'Safe for legal AI training data collection'
        }
    
    # Rule 2: Public domain books for AI fine-tuning are legally safe
    if responses.get('public_domain') == 'a':
        return {
            'safe': True,
            'status': 'green',
            'reason': 'Public domain (pre-1928) - no copyright restrictions',
            'recommendation': 'Safe for legal AI training data collection'
        }
    
    # Rule 3: No permission creates AI training copyright issues
    if responses.get('permission_type') == 'c':
        return {
            'safe': False,
            'status': 'red',
            'reason': 'No permission for copyrighted work',
            'recommendation': 'DO NOT USE - serious AI training copyright issues'
        }
    
    # Rule 4: Creative Commons AI training compatibility check
    if responses.get('permission_type') == 'b':
        if responses.get('cc_license') == 'yes':
            return {
                'safe': True,
                'status': 'green',
                'reason': 'Creative Commons license allows derivatives',
                'recommendation': 'Safe for Creative Commons AI training - provide attribution'
            }
        elif responses.get('cc_license') == 'unsure':
            return {
                'safe': False,
                'status': 'yellow',
                'reason': 'Creative Commons AI training compatibility unclear',
                'recommendation': 'VERIFY license terms before using'
            }
        else:
            return {
                'safe': False,
                'status': 'red',
                'reason': 'Creative Commons license prohibits derivatives',
                'recommendation': 'DO NOT USE - not compatible with Creative Commons AI training'
            }
    
    # Rule 5: Written permission requires documentation
    if responses.get('permission_type') == 'a':
        return {
            'safe': True,
            'status': 'yellow',
            'reason': 'Permission claimed - requires documentation',
            'recommendation': 'Safe for legal AI training data collection IF you have written contracts'
        }
    
    # Default: Unclear status means potential AI training copyright issues
    return {
        'safe': False,
        'status': 'yellow',
        'reason': 'Unclear copyright status',
        'recommendation': 'Verify legal status to avoid AI training copyright issues'
    }

def print_assessment(assessment):
    #Display assessment results for legal AI training data collection
    
    status_symbols = {
        'green': '✓ GREEN LIGHT',
        'yellow': '⚠ YELLOW LIGHT',
        'red': '✗ RED LIGHT'
    }
    
    print("\n" + "=" * 60)
    print("LEGAL AI TRAINING DATA COLLECTION ASSESSMENT".center(60))
    print("=" * 60)
    
    print(f"\nStatus: {status_symbols[assessment['status']]}")
    print(f"Reason: {assessment['reason']}")
    print(f"\nRecommendation:")
    print(f"  {assessment['recommendation']}")
    
    if assessment['status'] == 'green':
        print("\n✓ This sample meets legal AI training data collection standards")
    elif assessment['status'] == 'yellow':
        print("\n⚠ Use with caution - verify documentation to avoid AI training copyright issues")
    else:
        print("\n✗ HIGH RISK - serious AI training copyright issues likely")
    
    print("\n" + "=" * 60)    

#Documentation and Audit Trail (The Records Manager)
def save_sample_record(sample_data):
    #Save sample information for legal AI training data collection compliance
    filename = "training_samples_log.json"
    
    # Load existing records if file already exists
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            records = json.load(f)
    else:
        records = []  # Start with empty list if file doesn’t exist
    
    # Add new record to legal AI training data collection log
    records.append(sample_data)
    
    # Save updated records back to file
    with open(filename, 'w') as f:
        json.dump(records, indent=2, fp=f)
    
    print(f"\n✓ Sample logged for legal AI training data collection compliance")

def collect_metadata():
    #Collect information needed for legal AI training data collection documentation
    print("\nLet's record information for your legal AI training data collection log:")
    
    title = input("\nTitle or description: ").strip()
    author = input("Author name: ").strip()
    source = input("Source (book, website, etc.): ").strip()
    word_count = input("Approximate word count (optional): ").strip()
    
    return {
        'title': title,
        'author': author,
        'source': source,
        'word_count': word_count if word_count else 'not specified',
        'date_assessed': datetime.now().isoformat()
    }

def view_log():
    #View your legal AI training data collection assessment history
    filename = "training_samples_log.json"
    
    if not os.path.exists(filename):
        print("\nNo samples logged yet for legal AI training data collection.")
        return
    
    with open(filename, 'r') as f:
        records = json.load(f)
    
    clear_screen()
    print_header(f"Legal AI Training Data Collection Log ({len(records)} samples)")
    
    for i, record in enumerate(records, 1):
        print(f"\n{i}. {record['title']}")
        print(f"   Author: {record['author']}")
        print(f"   Source: {record['source']}")
        print(f"   Status: {record['assessment']['status'].upper()}")
        print(f"   Assessed: {record['date_assessed'][:10]}")
    
    wait_for_enter()

#Main Program Flow (The Office Manager)
def run_questionnaire():
    #Guide users through legal AI training data collection assessment
    
    clear_screen()
    print_header("Legal AI Training Data Collection - Copyright Safety Check")
    
    print("This tool helps you build AI dataset legally by documenting")
    print("copyright assessments. Answer honestly for your legal protection!")
    
    wait_for_enter()
    clear_screen()
    
    # Collect metadata for legal AI training data collection documentation
    metadata = collect_metadata()
    
    # Begin assessment to avoid AI training copyright issues
    responses = {}
    
    # Question 1: Own work check
    clear_screen()
    responses['own_work'] = question_own_work()
    
    # If own work, assessment complete - skip remaining questions
    if responses['own_work'] == 'a':
        clear_screen()
        assessment = assess_safety(responses)
        print_assessment(assessment)
        
        record = {**metadata, 'responses': responses, 'assessment': assessment}
        save_sample_record(record)
        return
    
    # Question 2: Public domain check for public domain books for AI fine-tuning
    clear_screen()
    responses['public_domain'] = question_public_domain()
    
    # If public domain, assessment complete
    if responses['public_domain'] == 'a':
        clear_screen()
        assessment = assess_safety(responses)
        print_assessment(assessment)
        
        record = {**metadata, 'responses': responses, 'assessment': assessment}
        save_sample_record(record)
        return
    
    # Question 3: Permission type for legal AI training data collection
    clear_screen()
    responses['permission_type'] = question_permission_type()
    
    # If Creative Commons, check AI training compatibility
    if responses['permission_type'] == 'b':
        clear_screen()
        responses['cc_license'] = question_cc_license()
    
    # Final assessment for legal AI training data collection
    clear_screen()
    assessment = assess_safety(responses)
    print_assessment(assessment)
    
    record = {**metadata, 'responses': responses, 'assessment': assessment}
    save_sample_record(record)

def main_menu():
    #Main interface for legal AI training data collection tool
    
    while True:
        clear_screen()
        print_header("Copyright Safety for Legal AI Training Data Collection")
        
        print("Choose an option:")
        print("  1. Assess a new text sample")
        print("  2. View assessment log")
        print("  3. About this tool")
        print("  4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            run_questionnaire()
            wait_for_enter()
        
        elif choice == '2':
            view_log()
        
        elif choice == '3':
            clear_screen()
            print_header("About Legal AI Training Data Collection Tool")
            print("This tool helps you build AI dataset legally by documenting")
            print("copyright assessments and identifying AI training copyright issues.")
            print("\nIMPORTANT DISCLAIMER:")
            print("This tool provides general guidance only.")
            print("It is NOT legal advice and cannot detect copyrights.")
            print("It helps document your legal AI training data collection process.")
            print("Consult a qualified attorney for legal questions.")
            print("\nTraffic Light System:")
            print("  GREEN: Safe for legal AI training data collection")
            print("  YELLOW: Verify before use to avoid AI training copyright issues")
            print("  RED: High risk - likely AI training copyright issues")
            wait_for_enter()
        
        elif choice == '4':
            print("\nThank you for prioritizing legal AI training data collection!")
            print("Remember: When in doubt, don't use it.")
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")
            wait_for_enter()

# The “On” Switch (Program Entry Point)
if __name__ == "__main__":
    main_menu()