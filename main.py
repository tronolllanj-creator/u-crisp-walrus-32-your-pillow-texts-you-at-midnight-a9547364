import os
import sys

'''Write the make.fun one-liner to output.'''

LINE = 'Folded in half for your midnight doom-scroll; my spine remembers.'

def main():
    assert len(LINE) < 140 and LINE.endswith('.')
    out_dir = '/output'
    out_path = os.path.join(out_dir, 'entry.txt')
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(LINE + '\n')
    except OSError:
        fallback_path = os.path.join(os.getcwd(), 'entry.txt')
        with open(fallback_path, 'w', encoding='utf-8') as f:
            f.write(LINE + '\n')
    print(f"pillow text ({len(LINE)} chars): {LINE}")

if __name__ == '__main__':
    main()
