import sys
from update_site import copy_static_files, generate_pages_recursively




def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    copy_static_files()
    generate_pages_recursively("content", "template.html", "docs", basepath)

main()
