import os

def get_files_info(working_directory, directory="."):
    # realpath of working dir that we pass in
    working_abs_realpath = os.path.abspath(working_directory)


    # prevent escape by normalising it against ../ with normpath
    #  we join the realpath with the dir specified within direcotry,var
    target_dir = os.path.normpath(os.path.join(working_abs_realpath, directory))


    # now check, if target_dir (specified by model) lies within working dir
    # get common path

    valid_common_path = os.path.commonpath([working_abs_realpath, target_dir]) == working_abs_realpath

    
    if not valid_common_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory' 

    # iterate over items in target dir, check if dir, if not reccord name and file size 

    dir_info = []
    for i in os.listdir(target_dir):
        i_path = os.path.join(target_dir, i)
        output_string = f"{i_path}: file_size={os.path.getsize(i_path)}, is dir={os.path.isdir(i_path)}" 
        dir_info.append(output_string)







        











    

    return working_abs_realpath, target_dir, valid_common_path, dir_info


test = get_files_info("test")

print(test)
