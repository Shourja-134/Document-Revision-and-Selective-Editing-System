import string

def clean_text(text):
    """Lowercase, remove punctuation, and collapse extra spaces."""
    result = ""
    for ch in text.lower():
        if ch not in string.punctuation:
            result += ch
    return " ".join(result.split())


def split_command(user_input):
    """Splits a command line while keeping text inside double quotes together."""
    parts = []
    current = ""
    in_quotes = False

    for ch in user_input:
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == " " and not in_quotes:
            if current != "":
                parts.append(current)
                current = ""
        else:
            current += ch

    if current != "":
        parts.append(current)
    return parts


class Node:
    """One paragraph node in our Doubly Linked List."""

    def __init__(self, pid, text):
        self.pid = pid
        self.text = text
        self.history = [text]   # List of past versions for this paragraph
        self.prev = None
        self.next = None


class DocumentSystem:
    def __init__(self):
        self.head = None
        self.tail = None
        self.nodes = {}          # Dict: paragraph_id -> Node
        self.undo_stack = []     # List used as a stack
        self.redo_stack = []     # List used as a stack
        self.revision_log = []   # List of dicts for global history

    def _log(self, op, pid, detail):
        entry = {
            "rev_id": len(self.revision_log) + 1,
            "op": op,
            "pid": pid,
            "detail": detail,
        }
        self.revision_log.append(entry)

    # --- Linked List Helpers ---

    def _append_node(self, node):
        node.prev = self.tail
        node.next = None
        if self.tail is not None:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self.nodes[node.pid] = node

    def _insert_between(self, node, prev_node, next_node):
        node.prev = prev_node
        node.next = next_node
        if prev_node is not None:
            prev_node.next = node
        else:
            self.head = node
        if next_node is not None:
            next_node.prev = node
        else:
            self.tail = node
        self.nodes[node.pid] = node

    def _remove_node(self, node):
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        del self.nodes[node.pid]

    # --- Paragraph Operations ---

    def insert(self, pid, text):
        if pid in self.nodes:
            print(f"Error: Paragraph '{pid}' already exists.")
            return
        node = Node(pid, text)
        self._append_node(node)

        self.undo_stack.append({"op": "INSERT", "pid": pid, "node": node})
        self.redo_stack.clear()
        self._log("INSERT", pid, text)
        print(f"Inserted {pid}.")

    def delete(self, pid):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        node = self.nodes[pid]
        prev_node = node.prev
        next_node = node.next
        self._remove_node(node)

        self.undo_stack.append({
            "op": "DELETE",
            "pid": pid,
            "node": node,
            "prev": prev_node,
            "next": next_node,
        })
        self.redo_stack.clear()
        self._log("DELETE", pid, node.text)
        print(f"Deleted {pid}.")

    def replace(self, pid, new_text, op_name="REPLACE"):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        node = self.nodes[pid]
        old_text = node.text
        node.text = new_text
        node.history.append(new_text)

        self.undo_stack.append({
            "op": op_name,
            "pid": pid,
            "old": old_text,
            "new": new_text,
        })
        self.redo_stack.clear()
        self._log(op_name, pid, f"{old_text} -> {new_text}")
        print(f"Updated {pid} ({op_name}).")

    # --- Word-Level Operations ---

    def insert_word(self, pid, index, word):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        words = self.nodes[pid].text.split()
        if index < 0 or index > len(words):
            print("Error: Word index out of bounds.")
            return
        words.insert(index, word)
        self.replace(pid, " ".join(words), "INSERT_WORD")

    def delete_word(self, pid, index):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        words = self.nodes[pid].text.split()
        if index < 0 or index >= len(words):
            print("Error: Word index out of bounds.")
            return
        words.pop(index)
        self.replace(pid, " ".join(words), "DELETE_WORD")

    def replace_word(self, pid, index, new_word):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        words = self.nodes[pid].text.split()
        if index < 0 or index >= len(words):
            print("Error: Word index out of bounds.")
            return
        words[index] = new_word
        self.replace(pid, " ".join(words), "REPLACE_WORD")

    # --- Undo / Redo / Selective Restore ---

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo.")
            return
        action = self.undo_stack.pop()
        op = action["op"]
        pid = action["pid"]

        if op == "INSERT":
            self._remove_node(action["node"])
        elif op == "DELETE":
            self._insert_between(action["node"], action["prev"], action["next"])
        else:
            node = self.nodes[pid]
            node.text = action["old"]
            node.history.pop()

        self.redo_stack.append(action)
        self._log("UNDO", pid, f"reverted {op}")
        print(f"Undid {op} on {pid}.")

    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo.")
            return
        action = self.redo_stack.pop()
        op = action["op"]
        pid = action["pid"]

        if op == "INSERT":
            self._append_node(action["node"])
        elif op == "DELETE":
            self._remove_node(action["node"])
        else:
            node = self.nodes[pid]
            node.text = action["new"]
            node.history.append(action["new"])

        self.undo_stack.append(action)
        self._log("REDO", pid, f"reapplied {op}")
        print(f"Redid {op} on {pid}.")

    def restore(self, pid, version_number):
        if pid not in self.nodes:
            print(f"Error: Paragraph '{pid}' not found.")
            return
        node = self.nodes[pid]
        if version_number < 1 or version_number > len(node.history):
            print(f"Error: Invalid version. Choose between 1 and {len(node.history)}.")
            return
        target_text = node.history[version_number - 1]
        self.replace(pid, target_text, f"RESTORE_v{version_number}")

    # --- Analytics & Duplicate Detection ---

    def word_frequencies(self):
        counts = {}
        curr = self.head
        while curr is not None:
            for word in clean_text(curr.text).split():
                if word in counts:
                    counts[word] += 1
                else:
                    counts[word] = 1
            curr = curr.next
        return sorted(counts.items(), key=lambda item: item[1], reverse=True)

    def find_duplicates(self):
        groups = {}
        curr = self.head
        while curr is not None:
            norm = clean_text(curr.text)
            if norm not in groups:
                groups[norm] = []
            groups[norm].append(curr.pid)
            curr = curr.next

        dupes = []
        for pids in groups.values():
            if len(pids) > 1:
                dupes.append(pids)
        return dupes

    # --- Display / Output ---

    def show_summary(self):
        print("\n=== 1. CURRENT DOCUMENT CONTENT ===")
        if self.head is None:
            print("  (Document is empty)")
        curr = self.head
        while curr is not None:
            print(f"  [{curr.pid}] (v{len(curr.history)}) {curr.text}")
            curr = curr.next

        print("\n=== 2. UNDO & REDO STACKS ===")
        print("  Undo Stack:", [f"{a['op']}({a['pid']})" for a in self.undo_stack])
        print("  Redo Stack:", [f"{a['op']}({a['pid']})" for a in self.redo_stack])

        print("\n=== 3. PARAGRAPH-WISE REVISION HISTORY ===")
        curr = self.head
        while curr is not None:
            print(f"  {curr.pid}:")
            for i in range(len(curr.history)):
                print(f"    v{i + 1}: {curr.history[i]}")
            curr = curr.next

        print("\n=== 4. MOST FREQUENT WORDS ===")
        freqs = self.word_frequencies()
        if not freqs:
            print("  (No words yet)")
        for word, count in freqs:
            print(f"  {word}: {count}")

        print("\n=== 5. DUPLICATE PARAGRAPH GROUPS ===")
        dupes = self.find_duplicates()
        if dupes:
            for group in dupes:
                print(f"  Duplicate IDs: {group}")
        else:
            print("  No duplicate paragraphs found.")

        print("\n=== 6. GLOBAL REVISION LOG ===")
        for entry in self.revision_log:
            print(f"  Rev {entry['rev_id']}: {entry['op']} on {entry['pid']} ({entry['detail']})")


def run_editor():
    doc = DocumentSystem()

    print("=== Document Revision and Selective Editing System ===")
    print("Commands:")
    print('  INSERT <id> "<text>"')
    print("  DELETE <id>")
    print('  REPLACE <id> "<new_text>"')
    print('  INSERT_WORD <id> <index> "<word>"')
    print("  DELETE_WORD <id> <index>")
    print('  REPLACE_WORD <id> <index> "<new_word>"')
    print("  UNDO")
    print("  REDO")
    print("  RESTORE <id> <version_number>")
    print("  SHOW")
    print("  EXIT")

    while True:
        user_input = input("\n> ").strip()
        if user_input == "":
            continue

        parts = split_command(user_input)
        cmd = parts[0].upper()

        if cmd == "EXIT":
            print("Exiting editor.")
            break
        elif cmd == "INSERT" and len(parts) == 3:
            doc.insert(parts[1], parts[2])
        elif cmd == "DELETE" and len(parts) == 2:
            doc.delete(parts[1])
        elif cmd == "REPLACE" and len(parts) == 3:
            doc.replace(parts[1], parts[2])
        elif cmd == "INSERT_WORD" and len(parts) == 4 and parts[2].isdigit():
            doc.insert_word(parts[1], int(parts[2]), parts[3])
        elif cmd == "DELETE_WORD" and len(parts) == 3 and parts[2].isdigit():
            doc.delete_word(parts[1], int(parts[2]))
        elif cmd == "REPLACE_WORD" and len(parts) == 4 and parts[2].isdigit():
            doc.replace_word(parts[1], int(parts[2]), parts[3])
        elif cmd == "UNDO" and len(parts) == 1:
            doc.undo()
        elif cmd == "REDO" and len(parts) == 1:
            doc.redo()
        elif cmd == "RESTORE" and len(parts) == 3 and parts[2].isdigit():
            doc.restore(parts[1], int(parts[2]))
        elif cmd == "SHOW" and len(parts) == 1:
            doc.show_summary()
        else:
            print("Invalid command or arguments. Check the command list above.")

run_editor()