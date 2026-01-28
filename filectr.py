import os
def create_file_with_content(filename, extension, prompt):

    full_filename = f"{filename}.{extension}"

    current_directory = os.getcwd()


    file_path = os.path.join(current_directory, full_filename)

    with open(file_path, 'w') as file:
        file.write(prompt)
        
        print(f"File '{full_filename}' created successfully in directory '{current_directory}'.")
