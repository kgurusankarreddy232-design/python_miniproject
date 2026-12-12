"""main.py - menu for the Pharmacy Medicine Search project.
Run:  python main.py            (uses pharmacy.txt)
      python main.py other.txt  (command-line argument: another data file)
"""
import sys
import search


def show_results(results):
    """Feature 4: clear 'not found' message."""
    if len(results) == 0:
        print("\n  Not found: no medicine matches your search.")
        return
    print(f"\n  {len(results)} medicine(s) found:")
    for med in results:
        print("  ", med)


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "pharmacy.txt"
    try:
        medicines, skipped = search.load_medicines(filename)
    except FileNotFoundError:
        print(f"Error: data file '{filename}' was not found.")
        return
    print(f"Loaded {len(medicines)} medicines." + (f" ({skipped} bad line(s) skipped)" if skipped else ""))

    while True:
        print("\n===== PHARMACY MEDICINE SEARCH =====")
        print("1. Search by name (part of name)")
        print("2. Search by ID")
        print("3. Show all medicines")
        print("4. Exit")
        try:
            choice = int(input("Enter choice (1-4): "))
            if choice == 1:
                show_results(search.search_by_name(medicines, input("Enter part of name: ")))
            elif choice == 2:
                med = search.search_by_id(medicines, input("Enter medicine ID: "))
                show_results([med] if med else [])
            elif choice == 3:
                show_results(medicines)
            elif choice == 4:
                print("Thank you. Goodbye!")
                break
            else:
                print("  Please choose a number between 1 and 4.")
        except ValueError:
            print("  Invalid input: please enter a number.")
        except search.EmptySearchError as error:
            print(f"  {error}")
        except (EOFError, KeyboardInterrupt):
            print("\n  Input closed. Exiting.")
            break
        finally:
            pass  # place for cleanup; kept to show try/except/finally


if __name__ == "__main__":
    main()