import threading
from collections import Counter
import sys

def count_words(thread_id, text_segment, shared_results):
    words = text_segment.lower().split()
    local_count = Counter(words)

    shared_results[thread_id] = local_count

    print(f"\n--- Thread {thread_id} Intermediate Output ---")
    for word, count in local_count.items():
        print(f"{word}: {count}")

def split_text(text, num_segments):
    words = text.split()
    segment_size = len(words) // num_segments
    segments = []

    for i in range(num_segments):
        start = i * segment_size
        if i == num_segments - 1:
            segments.append(" ".join(words[start:]))
        else:
            end = (i + 1) * segment_size
            segments.append(" ".join(words[start:end]))

    return segments

def main():
    if len(sys.argv) != 3:
        print("Usage: python multithreaded_word_count.py <input_file> <N>")
        sys.exit(1)

    file_name = sys.argv[1]
    num_segments = int(sys.argv[2])

    with open(file_name, "r", encoding="utf-8") as f:
        text_data = f.read()

    segments = split_text(text_data, num_segments)

    threads = []
    intermediate_results = {}

    for i in range(num_segments):
        t = threading.Thread(
            target=count_words,
            args=(i, segments[i], intermediate_results)
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    final_count = Counter()
    for result in intermediate_results.values():
        final_count.update(result)

    print("\n=== Final Consolidated Word Frequency ===")
    for word, count in final_count.items():
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()
