# Document Revision and Selective Editing System

A command-line text editing backend built in Python using core Data Structures and Algorithms (Doubly Linked List, Stacks, Lists, and Dictionaries). Instead of storing an entire document as a single string, it manages individual paragraphs with unique IDs, tracks full revision histories, supports Undo/Redo operations, enables selective restoration of specific paragraphs, and provides text analytics.

## Features

* **Doubly Linked List Storage:** Stores paragraphs in exact document order using `Node` objects (`pid`, `text`, `history`, `prev`, `next`) paired with a dictionary (`self.nodes`) for fast `O(1)` lookup by ID and instant deletions/undo re-insertions.
* **Paragraph-Level Editing:** Supports adding (`INSERT`), removing (`DELETE`), and replacing (`REPLACE`) entire paragraphs.
* **Word-Level Editing:** Supports inserting (`INSERT_WORD`), deleting (`DELETE_WORD`), and replacing (`REPLACE_WORD`) individual words inside any paragraph using 0-based indexing with bounds checking.
* **Undo / Redo Engine:** Maintains two LIFO stacks (`undo_stack` and `redo_stack`). Automatically clears `redo_stack` whenever a new edit is performed after an `UNDO`.
* **Selective Paragraph Restoration:** Restores a single chosen paragraph to an earlier version (`RESTORE <id> <version_number>`) without altering other paragraphs, while keeping the restoration itself reversible.
* **Global Revision Log:** Keeps an append-only chronological log (`revision_log`) recording every operation, target paragraph ID, and change detail.
* **Word-Frequency Analytics:** Counts and displays the most frequently occurring words across the active document (case-insensitive, punctuation removed).
* **Duplicate Paragraph Detection:** Normalizes paragraphs (lowercase, stripped of punctuation, extra whitespace collapsed) and groups matching paragraph IDs.
* **Interactive CLI:** Custom quote-aware command parser (`split_command()`) so multi-word sentences inside double quotes are handled cleanly without external libraries.

## Command Reference

| Command | Description |
| :--- | :--- |
| `INSERT <id> "<text>"` | Inserts a new paragraph with a unique ID at the end of the document. |
| `DELETE <id>` | Deletes the paragraph with the given ID. |
| `REPLACE <id> "<new_text>"` | Replaces the entire text of an existing paragraph. |
| `INSERT_WORD <id> <index> "<word>"` | Inserts a word at the 0-based word index in the paragraph. |
| `DELETE_WORD <id> <index>` | Deletes the word at the 0-based word index in the paragraph. |
| `REPLACE_WORD <id> <index> "<new_word>"` | Replaces the word at the 0-based word index in the paragraph. |
| `UNDO` | Reverts the most recent editing operation. |
| `REDO` | Reapplies the most recently undone operation. |
| `RESTORE <id> <version_number>` | Restores only the specified paragraph to the given 1-based version number. |
| `SHOW` | Displays document content, Undo/Redo stacks, per-paragraph history, word frequencies, duplicates, and the global revision log. |
| `EXIT` | Exits the editor. |

## Run Instructions

### Prerequisites

* Python 3.x (no external third-party libraries required)

### Steps

1. Save the Python source code as `document_editor.py`.
2. Open a terminal or command prompt in the folder containing the file.
3. Run the program:

   ```bash
   python document_editor.py
   ```

   *(On some systems, use `python3 document_editor.py`.)*

### Sample Usage Sequence

Type the following commands one by one after starting the program:

```text
INSERT P1 "Python is a programming language."
INSERT P2 "Python supports data structures."
REPLACE P1 "Python is an interpreted language."
DELETE P2
UNDO
UNDO
REDO
INSERT_WORD P1 3 "modern"
INSERT P3 "python   supports data   structures"
RESTORE P1 1
SHOW
EXIT
```

## File Structure

* `document_editor.py` — Complete implementation of the `Node` class, `DocumentSystem` class, text cleaning/parsing helpers, and interactive CLI loop.
* `README.md` — Project overview, features, command reference, and run instructions.

## System Flowchart

![Document Revision System Flowchart](Project_2_Flowchart.png)