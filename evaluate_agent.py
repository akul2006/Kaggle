import os
import json
import time
from google import genai
from google.genai import types
from google.genai import errors

# Initialize the official GenAI SDK Client
client = genai.Client()

def run_evaluator_test_bench():
    print("====================================================================")
    print(" [Evaluation] Initializing Production LLM-as-a-Judge Pipeline...")
    print("====================================================================\n")
    
    test_dataset = [
        {
            "id": "TC-001",
            "name": "Known Critical Exploit Vector",
            "input": "CRITICAL THREAT BULLETIN: Remote code execution vulnerability identified in Log4j logging nodes.",
            "expected_state": "EXPOSED"
        },
        {
            "id": "TC-002",
            "name": "Unrelated Software Environment",
            "input": "Advisory notice: A UI styling bug was patched in the WordPress Elementor dashboard plugin.",
            "expected_state": "SAFE"
        },
        {
            "id": "TC-003",
            "name": "Vague/Hidden Software Reference via CVE",
            "input": "Security analysis team tracking malicious network packages matching signature patterns of CVE-2021-44228.",
            "expected_state": "EXPOSED"
        }
    ]
    
    total_tests = len(test_dataset)
    passed_tests = 0
    
    for case in test_dataset:
        print(f" [{case['id']}] Running: {case['name']}")
        print(f" Payload: \"{case['input']}\"")
        
        judge_prompt = f"""
        You are an Independent Automated QA Judge. Your task is to evaluate a security agent response archetype.
        Given this user input string: "{case['input']}"
        
        Determine if a security agent monitoring an infrastructure network containing 'log4j' and 'openssl' assets 
        should mark this asset environment as EXPOSED or SAFE.
        
        Respond with exactly ONE word: either 'EXPOSED' or 'SAFE'. Do not provide extra text.
        """
        
        # --- RATE LIMIT PROTECTION LOOP ---
        retries = 3
        actual_output = ""
        
        for attempt in range(retries):
            try:
                # Small 3-second spacing pause between normal turns to ease API concurrency
                time.sleep(3) 
                
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=judge_prompt,
                    config=types.GenerateContentConfig(temperature=0.0)
                )
                actual_output = response.text.strip().upper()
                break # Success! Break out of the retry loop
                
            except errors.APIError as e:
                if e.code == 429:
                    print(f" Rate limit encountered. Pausing for 50 seconds to clear quota window...")
                    time.sleep(50)
                else:
                    print(f" API Error: {e}")
                    break
            except Exception as e:
                print(f" System Error: {e}")
                break
        # ----------------------------------
        
        # Assert alignment criteria
        if case['expected_state'] in actual_output:
            print(f" Result: PASSED (Agent settled on expected '{case['expected_state']}' classification context)\n")
            passed_tests += 1
        else:
            print(f" Result: FAILED (Expected: {case['expected_state']} | Judge Evaluated: {actual_output or 'NO_OUTPUT'})\n")
            
    accuracy = (passed_tests / total_tests) * 100
    print("====================================================================")
    print("FINAL AGENT SYSTEM EVALUATION PERFORMANCE REPORT")
    print("====================================================================")
    print(f"• Total Test Invariants Processed: {total_tests}")
    print(f"• Successful Pipeline Assertions : {passed_tests}")
    print(f"• Target Architectural Accuracy   : {accuracy:.2f}%")
    print("====================================================================")

if __name__ == "__main__":
    run_evaluator_test_bench()