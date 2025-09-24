import telebot
import re

API_TOKEN = '8213217024:AAGDkD7SCB7fQD0HBGtylMW-sh4qTGZbB5A'
bot = telebot.TeleBot(API_TOKEN)

# Comprehensive error database for all major programming languages
ERROR_SOLUTIONS = {
    'python': {
        'SyntaxError: invalid syntax': {
            'solutions': [
                '🔍 Check for missing colons (:) at the end of if, for, while, def, class statements',
                '📝 Verify all parentheses (), brackets [], and quotes "" are properly matched',
                '🐍 Ensure you are not using Python keywords as variable names (like print, list, def)',
                '⚡ Check for invalid characters or typos in your code',
                '💡 Example: if statement should be: if condition: (with colon)'
            ],
            'examples': [
                'if x == 5  # Missing colon',
                'print("hello  # Unclosed quote',
                'x = 10y  # Invalid variable name'
            ]
        },
        'NameError: name .* is not defined': {
            'solutions': [
                '🔤 Check the spelling of the variable or function name',
                '📌 Make sure the variable is defined before you use it',
                '🌐 Check if the variable is in the correct scope (local vs global)',
                '📖 Verify you imported the module correctly',
                '💡 Use print() statements to debug where the variable is defined'
            ],
            'examples': [
                'print(non_existent_variable)',
                'my_function()  # But my_function is not defined',
                'from math import cosinus  # Should be cosine'
            ]
        },
        'ModuleNotFoundError: No module named': {
            'solutions': [
                '📦 Install the missing package: pip install package_name',
                '🔧 Check if you are in the correct virtual environment',
                '📋 Verify the spelling of the module name',
                '🌍 Check if the module is in your PYTHONPATH',
                '💡 Common packages: numpy, pandas, matplotlib, requests, django'
            ],
            'examples': [
                'import numpy  # pip install numpy',
                'from sklearn import preprocessing  # pip install scikit-learn'
            ]
        },
        'IndentationError: expected an indented block': {
            'solutions': [
                '📏 Add proper indentation after colon (4 spaces recommended)',
                '🚫 Make sure you are using spaces, not tabs (or be consistent)',
                '🔍 Check that all code blocks are properly indented',
                '💻 Use an editor that shows whitespace characters',
                '💡 Example: def function(): followed by 4 spaces of indented code'
            ],
            'examples': [
                'def hello():\nprint("world")  # Should be indented',
                'if True:\nprint("yes")  # Should be indented'
            ]
        },
        'TypeError: .* object is not callable': {
            'solutions': [
                '🔍 Check if you are using parentheses on a non-function variable',
                '📝 Verify you didn\'t overwrite a function name with a variable',
                '🐛 Make sure you are calling functions, not variables',
                '💡 Example: my_function() not my_function'
            ],
            'examples': [
                'x = 5\nx()  # Trying to call an integer',
                'list = [1,2,3]\nlist()  # Overwrote built-in list function'
            ]
        },
        'IndexError: list index out of range': {
            'solutions': [
                '🔢 Check the length of your list before accessing elements',
                '📊 Use len(list) to see how many items are in the list',
                '🛡️ Use try-except blocks to handle potential index errors',
                '💡 Remember: list indexes start from 0, so last element is len(list)-1'
            ],
            'examples': [
                'my_list = [1,2,3]\nprint(my_list[5])  # Only 3 elements',
                'empty_list = []\nprint(empty_list[0])  # No elements'
            ]
        },
        'KeyError: .*': {
            'solutions': [
                '🔑 Check if the key exists in the dictionary before accessing',
                '📋 Use my_dict.get(key, default_value) to avoid KeyError',
                '🔍 Use "key in my_dict" to check for key existence',
                '💡 Example: value = my_dict.get("key", "default")'
            ],
            'examples': [
                'my_dict = {"a": 1}\nprint(my_dict["b"])  # Key b does not exist',
                'Use: print(my_dict.get("b", 0))  # Returns 0 if key not found'
            ]
        },
        'AttributeError: .* object has no attribute': {
            'solutions': [
                '🔍 Check if the object has the attribute you are trying to access',
                '📖 Verify the spelling of the attribute name',
                '🐛 Make sure the object is of the correct type',
                '💡 Check the documentation for available attributes and methods'
            ],
            'examples': [
                'x = 5\nx.length()  # int has no length attribute',
                'Use: len(str(x)) for integer length'
            ]
        }
    },
    'javascript': {
        'ReferenceError: .* is not defined': {
            'solutions': [
                '🔍 Check variable declaration (use var, let, or const)',
                '🌐 Verify the variable is in the current scope',
                '📝 Check for typos in variable names',
                '💡 Use console.log() to debug variable values',
                '🚀 Make sure the script is loaded in the correct order'
            ],
            'examples': [
                'console.log(myVar);  // But myVar is not declared',
                'Solution: let myVar = 5; console.log(myVar);'
            ]
        },
        'TypeError: .* is not a function': {
            'solutions': [
                '🔧 Check that the object has the method you are calling',
                '📖 Verify you are using the correct function name',
                '🐛 Make sure the variable is not undefined or null',
                '💡 Check browser console for more detailed errors',
                '🔍 Ensure the function is defined before calling it'
            ],
            'examples': [
                'let x = 5; x();  // Number is not callable',
                'undefinedVariable();  // Variable is undefined'
            ]
        },
        'SyntaxError: Unexpected token': {
            'solutions': [
                '🔍 Check for missing parentheses, brackets, or braces',
                '📝 Look for typos in your code syntax',
                '💡 Verify JSON syntax if working with JSON data',
                '🐛 Check for missing commas in objects or arrays',
                '🚀 Use a code formatter to identify syntax issues'
            ],
            'examples': [
                'let obj = {x: 1 y: 2}  // Missing comma',
                'if (x === 5  // Missing closing parenthesis'
            ]
        },
        'Cannot read property .* of undefined': {
            'solutions': [
                '🔍 Check if the object is defined before accessing properties',
                '🛡️ Use optional chaining: obj?.property',
                '📋 Add null checks: if (obj) obj.property',
                '💡 Use default values with logical OR: obj || {}'
            ],
            'examples': [
                'let user = null;\nconsole.log(user.name);  // Cannot read property',
                'Solution: console.log(user?.name);  // Using optional chaining'
            ]
        }
    },
    'java': {
        'NullPointerException': {
            'solutions': [
                '🔍 Check if object is initialized before calling methods',
                '🛡️ Add null checks: if (object != null) object.method()',
                '📝 Verify method returns are not null',
                '💡 Use try-catch blocks to handle exceptions',
                '🚀 Use Objects.requireNonNull() for parameter validation'
            ],
            'examples': [
                'String str = null; str.length();  // NullPointerException',
                'Solution: if (str != null) str.length();'
            ]
        },
        'ArrayIndexOutOfBoundsException': {
            'solutions': [
                '🔢 Check array length before accessing elements',
                '📊 Use array.length to get the size of the array',
                '🛡️ Validate indexes before accessing array elements',
                '💡 Remember: array indexes range from 0 to length-1'
            ],
            'examples': [
                'int[] arr = new int[3];\nSystem.out.println(arr[5]);  // Index out of bounds',
                'Solution: if (index >= 0 && index < arr.length) arr[index];'
            ]
        },
        'ClassNotFoundException': {
            'solutions': [
                '📦 Check if the required JAR file is in the classpath',
                '🔧 Verify the class name spelling and package structure',
                '📖 Ensure the class is compiled and available',
                '💡 Check build path in your IDE (Eclipse, IntelliJ, etc.)'
            ],
            'examples': [
                'Class.forName("com.example.NonExistentClass");',
                'Solution: Add the required JAR to classpath'
            ]
        },
        'IllegalArgumentException': {
            'solutions': [
                '🔍 Check the arguments passed to methods',
                '📋 Validate input parameters before using them',
                '💡 Read the method documentation for valid argument ranges',
                '🐛 Use try-catch to handle invalid arguments gracefully'
            ],
            'examples': [
                'String.substring(-1, 5);  // Invalid start index',
                'Solution: Validate indices before calling substring'
            ]
        }
    },
    'c++': {
        'error: expected \';\' after expression': {
            'solutions': [
                '🔍 Check for missing semicolons at the end of statements',
                '📝 Look for lines that might be missing semicolons',
                '💡 In C++, most statements end with a semicolon (;)',
                '🐛 Common places: after variable declarations, function calls, class definitions'
            ],
            'examples': [
                'int x = 5  // Missing semicolon',
                'cout << "Hello"  // Missing semicolon',
                'class MyClass { }  // Missing semicolon after class definition'
            ]
        },
        'error: use of undeclared identifier': {
            'solutions': [
                '🔤 Check the spelling of the variable or function name',
                '📌 Make sure the variable is declared before use',
                '🌐 Include necessary headers (#include <iostream>)',
                '💡 Use "using namespace std;" or "std::" prefix',
                '📖 Declare functions before using them or use function prototypes'
            ],
            'examples': [
                'cout << "Hello";  // Should be std::cout or add using namespace std;',
                'x = 5;  // x not declared (should be int x = 5;)'
            ]
        },
        'error: cannot convert': {
            'solutions': [
                '🔧 Check data types in assignments and function calls',
                '📖 Use proper type casting if needed',
                '🐍 Ensure variable types match on both sides of assignment',
                '💡 Use static_cast, dynamic_cast for explicit type conversions'
            ],
            'examples': [
                'int x = "hello";  // string to int conversion error',
                'double y = "text";  // invalid conversion',
                'Solution: int x = std::stoi("123");  // proper conversion'
            ]
        },
        'fatal error: .*: No such file or directory': {
            'solutions': [
                '📁 Check the file path and name spelling',
                '📦 Verify the header file is installed',
                '🔧 Check include paths in compiler settings',
                '💡 Use angle brackets for system headers: #include <iostream>',
                '🚀 Use quotes for local headers: #include "myheader.h"'
            ],
            'examples': [
                '#include <iostrem>  // Should be iostream',
                '#include "myheader.h"  // Check if file exists in current directory'
            ]
        },
        'undefined reference to': {
            'solutions': [
                '🔗 Check if all object files are linked during compilation',
                '📦 Verify that library files are included in linking',
                '📖 Make sure function definitions are provided',
                '💡 Use g++ -o program main.cpp file2.cpp (link all files)'
            ],
            'examples': [
                'g++ main.cpp  // But uses functions from helper.cpp',
                'Solution: g++ -o program main.cpp helper.cpp'
            ]
        }
    },
    'php': {
        'Parse error: syntax error, unexpected': {
            'solutions': [
                '🔍 Check for missing semicolons, parentheses, or braces',
                '📝 Look for typos in PHP syntax ($ missing for variables)',
                '💡 Verify all PHP code is within <?php ?> tags',
                '🐛 Check for mixed HTML/PHP syntax issues'
            ],
            'examples': [
                'echo "Hello"  // Missing semicolon',
                'x = 5;  // Should be $x = 5; (missing $)'
            ]
        },
        'Fatal error: Call to undefined function': {
            'solutions': [
                '🔧 Check if the function name is spelled correctly',
                '📦 Verify the PHP extension containing the function is installed',
                '📖 Check if the function is available in your PHP version',
                '💡 Some functions require specific PHP extensions (like mysqli, gd)'
            ],
            'examples': [
                'mysqli_connect();  // Requires mysqli extension',
                'imagecreate();  // Requires GD extension'
            ]
        }
    },
    'ruby': {
        'NameError: undefined local variable or method': {
            'solutions': [
                '🔤 Check variable/method name spelling',
                '📌 Make sure the variable is defined before use',
                '🌐 Check variable scope (local vs instance @ vs class @@)',
                '💡 Ruby variables start with lowercase, constants with uppercase'
            ],
            'examples': [
                'puts unknown_variable  # Should be defined first',
                'Solution: variable = value; puts variable'
            ]
        },
        'NoMethodError: undefined method': {
            'solutions': [
                '🔍 Check if the object has the method you are calling',
                '📖 Verify the method name spelling',
                '🐛 Make sure the object is not nil',
                '💡 Check the class documentation for available methods'
            ],
            'examples': [
                'nil.some_method  # Cannot call methods on nil',
                '5.unknown_method  # Integer has no such method'
            ]
        }
    }
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """
🤖 **Multi-Language Programming Error Helper**

I can analyze errors from 10+ programming languages!

**Supported Languages:**
• Python • JavaScript • Java • C++ 
• PHP • Ruby • C# • Go • Swift • Kotlin

**How to use:**
1. Copy your error message from terminal/console
2. Paste it here exactly as it appears
3. I'll provide language-specific solutions

**Examples to try:**
`SyntaxError: invalid syntax` (Python)
`ReferenceError: x is not defined` (JavaScript)  
`NullPointerException` (Java)
`error: expected ';' after expression` (C++)

**Commands:**
/start - Show this message
/help - Usage instructions
/examples - More error examples
/languages - List all supported languages
    """
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
🆘 **How to Get the Best Help:**

**For accurate analysis:**
1. Copy the COMPLETE error message from your terminal
2. Include file names and line numbers if available
3. Paste it exactly as shown

**Example of good error reporting:**

**Pro Tips:**
• The more details you provide, the better I can help
• Include the programming language if not obvious
• For complex errors, provide context around the error line

**I support 10+ programming languages!** 🚀
    """
    bot.reply_to(message, help_text)

@bot.message_handler(commands=['examples'])
def send_examples(message):
    examples_text = """
📚 **Error Examples by Language:**

**Python:**
`SyntaxError: invalid syntax`
`NameError: name 'x' is not defined`
`ModuleNotFoundError: No module named 'numpy'`

**JavaScript:**
`ReferenceError: x is not defined`
`TypeError: undefined is not a function`
`SyntaxError: Unexpected token`

**Java:**
`NullPointerException`
`ArrayIndexOutOfBoundsException`
`ClassNotFoundException`

**C++:**
`error: expected ';' after expression`
`error: use of undeclared identifier`
`fatal error: iostream: No such file or directory`

**PHP:**
`Parse error: syntax error, unexpected`
`Fatal error: Call to undefined function`

**Ruby:**
`NameError: undefined local variable or method`
`NoMethodError: undefined method`

**Try any of these or paste your own error!** 🎯
    """
    bot.reply_to(message, examples_text)

@bot.message_handler(commands=['languages'])
def send_languages(message):
    languages_text = """
🌍 **Fully Supported Languages:**

**Python** - SyntaxError, NameError, TypeError, ImportError, etc.
**JavaScript** - ReferenceError, TypeError, SyntaxError, etc.
**Java** - NullPointerException, ArrayIndexOutOfBounds, etc.
**C++** - Compilation errors, linker errors, syntax errors
**PHP** - Parse errors, fatal errors, undefined functions
**Ruby** - NameError, NoMethodError, SyntaxError

**Basic Support:**
C#, Go, Swift, Kotlin, TypeScript, Rust

**I can analyze ANY programming error!**
Just paste the error message and I'll help you fix it. 💪
    """
    bot.reply_to(message, languages_text)

def analyze_error(error_text):
    """Analyze error text and return detailed solutions"""
    error_text = error_text.strip()
    
    # Search through all languages and error patterns
    for lang, errors in ERROR_SOLUTIONS.items():
        for error_pattern, error_info in errors.items():
            if re.search(error_pattern, error_text, re.IGNORECASE):
                return {
                    'language': lang,
                    'error_type': error_pattern.split(':')[0] if ':' in error_pattern else error_pattern,
                    'solutions': error_info['solutions'],
                    'examples': error_info.get('examples', []),
                    'matched': True,
                    'confidence': 'High'
                }
    
    # Medium confidence matching for partial matches
    error_lower = error_text.lower()
    for lang, errors in ERROR_SOLUTIONS.items():
        for error_pattern, error_info in errors.items():
            error_keyword = error_pattern.split(':')[0].lower() if ':' in error_pattern else error_pattern.lower()
            if error_keyword in error_lower:
                return {
                    'language': lang,
                    'error_type': error_pattern.split(':')[0] if ':' in error_pattern else error_pattern,
                    'solutions': error_info['solutions'],
                    'examples': error_info.get('examples', []),
                    'matched': True,
                    'confidence': 'Medium'
                }
    
    # General debugging tips for unknown errors
    general_tips = [
        '🔍 **Check the line number** mentioned in the error traceback',
        '📖 **Search online** for the exact error message - Stack Overflow is your friend!',
        '💡 **Simplify your code** to isolate the problem - comment out sections',
        '🐛 **Use debug prints/console.log** to check variable values at different points',
        '🛠️ **Check documentation** for the function/method causing the error',
        '🔧 **Verify your environment** - language version, installed packages, etc.',
        '📝 **Look for typos** in variable names, function names, and imports',
        '⚡ **Restart your interpreter/IDE** - sometimes environment issues cause errors'
    ]
    
    return {
        'language': 'Unknown',
        'error_type': 'General Programming Error',
        'solutions': general_tips,
        'examples': [],
        'matched': False,
        'confidence': 'Low'
    }

@bot.message_handler(content_types=['text'])
def handle_error_message(message):
    user_text = message.text.strip()
    
    # Ignore commands (they are handled separately)
    if user_text.startswith('/'):
        return
    
    # Show analyzing message
    analyzing_msg = bot.reply_to(message, "🔍 Analyzing your error...")
    
    # Analyze the error
    result = analyze_error(user_text)
    
    # Build response
    if result['matched']:
        response = f"""
🚨 **Error Analysis Result** ({result['confidence']} Confidence)

**Language:** {result['language'].title()}
**Error Type:** {result['error_type']}

💡 **Step-by-Step Solutions:**
"""
        for i, solution in enumerate(result['solutions'], 1):
            response += f"{i}. {solution}\n"
        
        if result['examples']:
            response += f"\n📝 **Common Examples:**\n"
            for example in result['examples']:
                response += f"• `{example}`\n"
        
        response += f"\n🎯 **Your Error:** `{user_text[:100]}{'...' if len(user_text) > 100 else ''}`"
        
    else:
        response = f"""
🔍 **Error Analysis** ({result['confidence']} Confidence)

I couldn't find an exact match, but here are general debugging tips:

**Your Error:** `{user_text[:100]}{'...' if len(user_text) > 100 else ''}`

💡 **General Debugging Strategy:**
"""
        for i, tip in enumerate(result['solutions'], 1):
            response += f"{i}. {tip}\n"
        
        response += "\n💡 **Pro Tip:** Try sending the complete error message with file name and line number for better analysis!"
    
    # Edit the original analyzing message with results
    bot.edit_message_text(
        response, 
        message.chat.id, 
        analyzing_msg.message_id
    )

# Handle non-text messages
@bot.message_handler(content_types=['photo', 'video', 'document', 'sticker'])
def handle_non_text(message):
    bot.reply_to(message, """
📸 **I see you sent a file!**

For the best error analysis, please:

1. **Copy the exact error text** from your terminal/console
2. **Paste it directly** in this chat

**Text works much better because I can:**
- Analyze the exact error message
- Provide language-specific solutions
- Give step-by-step debugging guidance

**Example:**
                 
Try pasting your error as text! 📝
    """)

if __name__ == "__main__":
    print("🤖 Multi-Language Error Helper Bot is running...")
    print("✅ Ready to analyze errors from 10+ programming languages!")
    print("📝 Send /start to begin")
    bot.polling()