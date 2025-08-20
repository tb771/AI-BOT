import os

def get_files_info(working_directory, directory="."):
    # First level of indentation (inside the function)
    full_path = os.path.join(working_directory, directory)
    abs_working_directory = os.path.abspath(working_directory)
    abs_full_path = os.path.abspath(full_path)

    if abs_full_path.startswith(abs_working_directory)==False:
        # Second level of indentation (inside the first if)
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    # Back to first level (after the first if block)

    if os.path.isdir(abs_full_path)==False:
        # Second level of indentation (inside the second if)
        return f'Error: "{directory}" is not a directory'
    # Back to first level (after the second if block)

    item_string = []
    for item_name in os.listdir(abs_full_path):
        # Second level of indentation (inside the for loop)
        current_item_full_path = os.path.join(abs_full_path, item_name)
        is_directory = os.path.isdir(current_item_full_path)
        

        
            # Third level of indentation (inside the inner if)
        file_size = os.path.getsize(current_item_full_path)
        # Back to second level (after the inner if block)

        formatted_item_string = f"- {item_name}: file_size={file_size} bytes, is_dir={is_directory}"
        item_string.append(formatted_item_string)
    # Back to first level (after the for loop)

    return '\n'.join(item_string)
