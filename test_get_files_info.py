from functions.get_files_info import get_files_info

print("Results for current directory:")
print(get_files_info("calculator", "."))

print("Results 'pkg' current directory:")
print(get_files_info("calculator", "pkg"))

print("Results '/bin' current directory:")
print(get_files_info("calculator", "/bin"))

print("Results '../' current directory:")
print(get_files_info("calculator", "../"))
