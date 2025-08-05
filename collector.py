import os

def combine_txt_files(folder_path, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for filename in os.listdir(folder_path):
            if filename.endswith('.txt'):
                file_path = os.path.join(folder_path, filename)
                with open(file_path, 'r', encoding='utf-8') as infile:
                    outfile.write(f"--- {filename} ---\n")  # Optional: add filename as a header
                    outfile.write(infile.read())
                    outfile.write("\n\n")  # Separate files with newlines


if __name__=="__main__":
    folder_path = 'C:/Users/azebic/OneDrive - Australian Energy Market Operator/Desktop/Notes/2025-07'
    output_file = folder_path + '/summary.txt'
    combine_txt_files(folder_path, output_file)
