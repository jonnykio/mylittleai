from functions.get_files_info import get_files_info

def main():
    result_current = get_files_info("calculator", ".")
    print(f"Result for current directory: {result_current}")

    result_pkg = get_files_info("calculator", "pkg")
    print(f"Result for 'pkg' directory: {result_pkg}")

    result_bin = get_files_info("calculator", "/bin")
    print(f"Result for '/bin' directory: {result_bin}")

    result_parent = get_files_info("calculator", "../")
    print(f"Result for '../' directory: {result_parent}")

if __name__ == "__main__":
    main()
