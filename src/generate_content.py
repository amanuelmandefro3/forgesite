import os

from markdown_blocks import markdown_to_html_node, extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown_content = f.read()

    with open(template_path, "r") as f:
        template_content = f.read()

    node = markdown_to_html_node(markdown_content)
    html_string = node.to_html()

    title = extract_title(markdown_content)

    # inject content
    template_content = template_content.replace("{{ Title }}", title)
    template_content = template_content.replace("{{ Content }}", html_string)

    # 🔥 fix paths for GitHub Pages
    template_content = template_content.replace('href="/', f'href="{basepath}')
    template_content = template_content.replace('src="/', f'src="{basepath}')

    # ensure directory exists
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(template_content)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for item in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, item)
        dst_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(src_path):
            if not item.endswith(".md"):
                continue

            dst_path = dst_path.replace(".md", ".html")

            generate_page(src_path, template_path, dst_path, basepath)

        else:
            generate_pages_recursive(
                src_path,
                template_path,
                dst_path,
                basepath
            )