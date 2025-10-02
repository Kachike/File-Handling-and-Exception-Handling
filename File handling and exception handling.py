import os

class FileTransformer:
    """
    A class to read files, transform content, and write modified versions
    """
    
    def _init_(self):
        self.supported_transformations = {
            '1': ('UPPERCASE', self._to_uppercase),
            '2': ('lowercase', self._to_lowercase),
            '3': ('Title Case', self._to_title_case),
            '4': ('Reverse Lines', self._reverse_lines),
            '5': ('Remove Empty Lines', self._remove_empty_lines),
            '6': ('Add Line Numbers', self._add_line_numbers),
            '7': ('Word Count per Line', self._add_word_count),
            '8': ('Encrypt (Caesar Cipher)', self._encrypt_text),
            '9': ('Decrypt (Caesar Cipher)', self._decrypt_text),
        }
    
    def display_transformations(self):
        """Display available transformation options"""
        print("\n📝 Available Transformations:")
        print("-" * 40)
        for key, (name, _) in self.supported_transformations.items():
            print(f"{key}. {name}")
        print("-" * 40)
    
    def _to_uppercase(self, content):
        """Convert content to uppercase"""
        return content.upper()
    
    def _to_lowercase(self, content):
        """Convert content to lowercase"""
        return content.lower()
    
    def _to_title_case(self, content):
        """Convert content to title case"""
        return content.title()
    
    def _reverse_lines(self, content):
        """Reverse the order of lines"""
        lines = content.split('\n')
        return '\n'.join(reversed(lines))
    
    def _remove_empty_lines(self, content):
        """Remove empty lines from content"""
        lines = content.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]
        return '\n'.join(non_empty_lines)
    
    def _add_line_numbers(self, content):
        """Add line numbers to each line"""
        lines = content.split('\n')
        numbered_lines = [f"{i+1:3d}. {line}" for i, line in enumerate(lines)]
        return '\n'.join(numbered_lines)
    
    def _add_word_count(self, content):
        """Add word count at the end of each line"""
        lines = content.split('\n')
        transformed_lines = []
        for line in lines:
            word_count = len(line.split())
            transformed_lines.append(f"{line} [{word_count} words]")
        return '\n'.join(transformed_lines)
    
    def _encrypt_text(self, content, shift=3):
        """Simple Caesar cipher encryption"""
        encrypted = []
        for char in content:
            if char.isalpha():
                shift_base = 65 if char.isupper() else 97
                encrypted.append(chr((ord(char) - shift_base + shift) % 26 + shift_base))
            else:
                encrypted.append(char)
        return ''.join(encrypted)
    
    def _decrypt_text(self, content, shift=3):
        """Simple Caesar cipher decryption"""
        return self._encrypt_text(content, -shift)
    
    def read_file(self, filename):
        """
        Read file content with error handling
        Returns: (success: bool, content: str or error_message: str)
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                return True, content
                
        except FileNotFoundError:
            return False, f"❌ Error: File '{filename}' not found."
        except PermissionError:
            return False, f"❌ Error: Permission denied to read '{filename}'."
        except UnicodeDecodeError:
            return False, f"❌ Error: Cannot decode '{filename}'. Try a different encoding."
        except Exception as e:
            return False, f"❌ Unexpected error: {e}"
    
    def write_file(self, filename, content):
        """
        Write content to file with error handling
        """
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(content)
            return True, f"✅ Successfully written to '{filename}'"
            
        except PermissionError:
            return False, f"❌ Error: Permission denied to write to '{filename}'."
        except Exception as e:
            return False, f"❌ Unexpected error: {e}"
    
    def transform_content(self, transformation_choice, content):
        """
        Apply the selected transformation to content
        """
        if transformation_choice in self.supported_transformations:
            transform_name, transform_func = self.supported_transformations[transformation_choice]
            
            # Special handling for encryption/decryption
            if transformation_choice in ['8', '9']:
                try:
                    shift = int(input("Enter shift value for cipher (default 3): ") or 3)
                    transformed = transform_func(content, shift)
                except ValueError:
                    return False, "❌ Invalid shift value. Please enter a number."
            else:
                transformed = transform_func(content)
            
            return True, transformed, transform_name
        else:
            return False, None, "❌ Invalid transformation choice."
    
    def preview_changes(self, original, transformed):
        """
        Show a preview of changes
        """
        print("\n📊 Change Preview:")
        print("=" * 50)
        print("ORIGINAL (first 5 lines):")
        print("-" * 25)
        original_lines = original.split('\n')[:5]
        for line in original_lines:
            print(line[:80] + "..." if len(line) > 80 else line)
        
        print("\nTRANSFORMED (first 5 lines):")
        print("-" * 25)
        transformed_lines = transformed.split('\n')[:5]
        for line in transformed_lines:
            print(line[:80] + "..." if len(line) > 80 else line)
        print("=" * 50)

def main_file_transformer():
    """
    Main function for the File Read & Write Challenge
    """
    transformer = FileTransformer()
    
    print("🖋 FILE READ & WRITE CHALLENGE")
    print("=" * 50)
    
    # Get input file
    input_file = input("Enter the input filename: ").strip()
    
    # Read file
    success, content = transformer.read_file(input_file)
    if not success:
        print(content)  # Error message
        return
    
    print(f"✅ Successfully read '{input_file}'")
    print(f"📊 File stats: {len(content)} characters, {len(content.splitlines())} lines")
    
    # Show transformation options
    transformer.display_transformations()
    
    # Get transformation choice
    while True:
        choice = input("\nChoose transformation (1-9): ").strip()
        success, transformed_content, message = transformer.transform_content(choice, content)
        
        if success:
            transform_name = message
            break
        else:
            print(message)
    
    # Preview changes
    transformer.preview_changes(content, transformed_content)
    
    # Get output file
    output_file = input(f"\nEnter output filename (or press Enter for 'transformed_{input_file}'): ").strip()
    if not output_file:
        output_file = f"transformed_{input_file}"
    
    # Confirm overwrite if file exists
    if os.path.exists(output_file):
        confirm = input(f"⚠  File '{output_file}' exists. Overwrite? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Operation cancelled.")
            return
    
    # Write transformed content
    success, message = transformer.write_file(output_file, transformed_content)
    print(message)
    
    if success:
        print(f"🎉 Transformation '{transform_name}' completed successfully!")
        print(f"📁 Original: {input_file}")
        print(f"📁 Modified: {output_file}")

# Run the file transformer
if _name_ == "_main_":
    main_file_transformer()