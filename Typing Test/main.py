import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",
    "I scream, you scream, we all scream for ice cream."
]

def measure_accuracy(user_input, test_sentence):
    correct_words = sum(1 for u, t in zip(user_input.split(), test_sentence.split()) if u == t)
    accuracy = (correct_words / len(test_sentence.split())) * 100 if test_sentence.split() else 0                   
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence:")
    print(test_sentence)

    input("Press Enter when you're ready to start...")
    start_time = time.time()
    user_input = input("\nStart typing:\n")
    end_time = time.time()
    time_taken = end_time - start_time
    word_count = len(test_sentence.split(" "))

    print("Results:")     
    print(f"Time taken: {time_taken} seconds") 
    print(f"Word Typed: {word_count}")
    print(f"Typing Speed: {round((word_count / time_taken) * 60, 2)} words per minute")
    accuracy = measure_accuracy(user_input, test_sentence)
    print(f"Accuracy: {accuracy:.2f}%")

typing_test()
