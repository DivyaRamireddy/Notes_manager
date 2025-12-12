# notes_manager.py
# Notes Manager CLI — create, view, edit, delete, tag and search notes (JSON storage)

import json
import os
from datetime import datetime

DATA_FILE = "notes.json"

def load_notes():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_notes(notes):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)

def new_note(notes):
    title = input("Title: ").strip()
    body = input("Body: ").strip()
    tags_input = input("Tags (comma separated): ").strip()
    tags = [t.strip().lower() for t in tags_input.split(",") if t.strip()]
    note = {
        "id": int(datetime.now().timestamp() * 1000),
        "title": title,
        "body": body,
        "tags": tags,
        "created": datetime.now().isoformat(),
        "updated": datetime.now().isoformat()
    }
    notes.append(note)
    save_notes(notes)
    print("Note added.\n")

def list_notes(notes, brief=True):
    if not notes:
        print("No notes found.\n")
        return
    for n in notes:
        if brief:
            print(f"[{n['id']}] {n['title']}  (tags: {', '.join(n['tags'])})")
        else:
            print("-" * 40)
            print(f"ID: {n['id']}")
            print(f"Title: {n['title']}")
            print(f"Tags: {', '.join(n['tags'])}")
            print(f"Created: {n['created']}")
            print(f"Updated: {n['updated']}\n")
            print(n['body'])
            print("-" * 40)
    print()

def find_note(notes, nid):
    for n in notes:
        if str(n["id"]) == str(nid):
            return n
    return None

def view_note(notes):
    nid = input("Enter note ID: ").strip()
    n = find_note(notes, nid)
    if not n:
        print("Note not found.\n")
        return
    list_notes([n], brief=False)

def edit_note(notes):
    nid = input("Enter note ID to edit: ").strip()
    n = find_note(notes, nid)
    if not n:
        print("Note not found.\n")
        return
    title = input(f"Title [{n['title']}]: ").strip()
    body = input(f"Body (leave blank to keep): ").strip()
    tags_input = input(f"Tags (comma separated) [{', '.join(n['tags'])}]: ").strip()

    if title:
        n['title'] = title
    if body:
        n['body'] = body
    if tags_input:
        n['tags'] = [t.strip().lower() for t in tags_input.split(",") if t.strip()]
    n['updated'] = datetime.now().isoformat()
    save_notes(notes)
    print("Note updated.\n")

def delete_note(notes):
    nid = input("Enter note ID to delete: ").strip()
    n = find_note(notes, nid)
    if not n:
        print("Note not found.\n")
        return
    notes.remove(n)
    save_notes(notes)
    print("Note deleted.\n")

def search_notes(notes):
    query = input("Search (keyword or tag with #tag): ").strip().lower()
    if not query: 
        print("Empty query.\n")
        return
    results = []
    if query.startswith("#"):
        tag = query[1:]
        results = [n for n in notes if tag in n.get("tags",[])]
    else:
        for n in notes:
            if query in n.get("title","").lower() or query in n.get("body","").lower():
                results.append(n)
    if not results:
        print("No matches.\n")
        return
    list_notes(results)

def export_notes(notes):
    fname = input("Export filename (e.g., export.json): ").strip() or "export.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)
    print(f"Notes exported to {fname}\n")

def import_notes(notes):
    fname = input("Import filename (e.g., export.json): ").strip()
    if not os.path.exists(fname):
        print("File not found.\n")
        return
    try:
        with open(fname, "r", encoding="utf-8") as f:
            imported = json.load(f)
        # assign new ids to imported notes to avoid collisions
        for item in imported:
            item['id'] = int(datetime.now().timestamp() * 1000)
            item['created'] = datetime.now().isoformat()
            item['updated'] = datetime.now().isoformat()
            notes.append(item)
        save_notes(notes)
        print("Import complete.\n")
    except Exception as e:
        print("Could not import:", e, "\n")

def menu():
    print("""Notes Manager — options:
1. New note
2. List notes (brief)
3. View note (full)
4. Edit note
5. Delete note
6. Search notes (keyword or #tag)
7. Export notes
8. Import notes
9. List notes (full)
0. Exit
""")

def main():
    notes = load_notes()
    while True:
        menu()
        choice = input("Choice: ").strip()
        if choice == "1":
            new_note(notes)
        elif choice == "2":
            list_notes(notes, brief=True)
        elif choice == "3":
            view_note(notes)
        elif choice == "4":
            edit_note(notes)
        elif choice == "5":
            delete_note(notes)
        elif choice == "6":
            search_notes(notes)
        elif choice == "7":
            export_notes(notes)
        elif choice == "8":
            import_notes(notes)
        elif choice == "9":
            list_notes(notes, brief=False)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()
