# ZombieCoder VS Code Integration Guide

🧠 **Complete Guide to Using ZombieCoder AI Agents in VS Code**

## Overview

This guide will help you set up and use the ZombieCoder VS Code extension to work with any file or folder on your computer. The extension provides AI-powered coding assistance without any cloud dependency.

## 🚀 Quick Start

### Step 1: Start the ZombieCoder Server

1. **Open Command Prompt/Terminal**
2. **Navigate to your ZombieCoder directory**
3. **Run the server starter:**
   ```bash
   scripts/start-zombiecoder-server.bat
   ```

### Step 2: Install VS Code Extension

1. **Run the extension installer:**
   ```bash
   scripts/install-vscode-extension.bat
   ```

2. **Restart VS Code**

### Step 3: Start Using AI Agents

1. **Open any file or folder** in VS Code
2. **Use keyboard shortcuts** or **Command Palette** (`Ctrl+Shift+P`)
3. **Type "ZombieCoder"** to see all available commands

## 📋 Available Commands

### Chat Commands
- **ZombieCoder: Chat with Local Agent** (`Ctrl+Shift+Z`)
  - Chat with any AI agent about coding, debugging, or general questions

### Code Analysis Commands
- **ZombieCoder: Code Review** (`Ctrl+Shift+R`)
  - Get detailed code review with suggestions for improvement
- **ZombieCoder: Analyze Current File** (`Ctrl+Shift+A`)
  - Comprehensive analysis of the current file
- **ZombieCoder: Explain Code**
  - Explain selected code (right-click context menu)

### Code Generation Commands
- **ZombieCoder: Generate Code** (`Ctrl+Shift+G`)
  - Generate code based on your description
- **ZombieCoder: Fix Code**
  - Fix selected code (right-click context menu)

### Documentation Commands
- **ZombieCoder: Generate Documentation** (`Ctrl+Shift+D`)
  - Generate comprehensive documentation for your code
- **ZombieCoder: Optimize Code** (`Ctrl+Shift+O`)
  - Optimize code for performance and best practices

### Utility Commands
- **ZombieCoder: Check Server Status**
  - Check if ZombieCoder server is running

## 🤖 Available AI Agents

### Core Agents
1. **Assistant** - General purpose AI assistant
2. **Coder** - Specialized in code generation and optimization
3. **Code Reviewer** - Expert in code analysis and review
4. **Code Explainer** - Specialized in explaining code
5. **Code Fixer** - Expert in fixing code issues

### Specialized Agents
6. **Creative Coder** - Creative solutions and innovative approaches
7. **Business Analyst** - Business logic and requirements analysis
8. **Learning Assistant** - Educational content and tutorials
9. **Security Expert** - Security analysis and best practices
10. **Translator** - Code translation and language conversion

## 🎯 Usage Examples

### Example 1: Chat with AI Agent
1. Press `Ctrl+Shift+Z`
2. Select an agent (e.g., "Coder")
3. Type your question: "How do I create a React component?"
4. Get detailed response in a new markdown file

### Example 2: Code Review
1. Open a code file
2. Press `Ctrl+Shift+R`
3. Select an agent (e.g., "Code Reviewer")
4. Get comprehensive code review with suggestions

### Example 3: Generate Documentation
1. Open a code file
2. Press `Ctrl+Shift+D`
3. Select an agent (e.g., "Coder")
4. Get complete documentation in markdown format

### Example 4: Fix Code Issues
1. Select problematic code
2. Right-click and choose "ZombieCoder: Fix Code"
3. Get corrected code with improvements

## ⌨️ Keyboard Shortcuts

| Command | Shortcut | Description |
|---------|----------|-------------|
| Chat with Agent | `Ctrl+Shift+Z` | Open chat with AI agent |
| Code Review | `Ctrl+Shift+R` | Review current file |
| Analyze File | `Ctrl+Shift+A` | Analyze current file |
| Generate Docs | `Ctrl+Shift+D` | Generate documentation |
| Optimize Code | `Ctrl+Shift+O` | Optimize current file |

## 🖱️ Context Menu Commands

Right-click on selected code to access:
- **ZombieCoder: Explain Code** - Explain selected code
- **ZombieCoder: Fix Code** - Fix selected code
- **ZombieCoder: Analyze Current File** - Analyze entire file
- **ZombieCoder: Generate Documentation** - Generate docs
- **ZombieCoder: Optimize Code** - Optimize entire file

## ⚙️ Configuration

### Extension Settings

Open VS Code settings (`Ctrl+,`) and search for "ZombieCoder":

- **zombiecoder.apiUrl** - URL of the ZombieCoder server (default: `http://localhost:5000`)
- **zombiecoder.defaultAgent** - Default agent to use for commands

### Server Configuration

The ZombieCoder server should be running on `http://localhost:5000` with these endpoints:

- `/api/vscode/status` - Server status check
- `/api/vscode/chat` - Chat with agents
- `/api/vscode/analyze` - Code analysis
- `/api/vscode/generate-docs` - Documentation generation
- `/api/vscode/optimize` - Code optimization
- `/api/vscode/fix` - Code fixing
- `/api/vscode/explain` - Code explanation
- `/api/vscode/agents` - List available agents

## 🔧 Advanced Setup

### Manual Installation

If the automatic installer doesn't work:

1. **Navigate to extension directory:**
   ```bash
   cd scripts/vscode-extension
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Compile extension:**
   ```bash
   npm run compile
   ```

4. **Install extension:**
   ```bash
   code --install-extension .
   ```

### Development Mode

For developers who want to modify the extension:

1. **Watch for changes:**
   ```bash
   npm run watch
   ```

2. **Test changes:**
   - Reload VS Code window (`Ctrl+Shift+P` → "Developer: Reload Window")
   - Test commands in any file

## 🚨 Troubleshooting

### Common Issues

#### Server Not Running
```
❌ ZombieCoder server is not running. Please start the server first.
```

**Solution:**
1. Start the ZombieCoder server: `scripts/start-zombiecoder-server.bat`
2. Check server status: Use "ZombieCoder: Check Server Status" command

#### Extension Not Working
1. **Check server status** using the command palette
2. **Restart VS Code** after installation
3. **Verify server URL** in settings (`Ctrl+,` → search "zombiecoder")
4. **Check console** for error messages (`Help` → `Toggle Developer Tools`)

#### "Failed to connect to ZombieCoder server"
- Ensure server is running on `http://localhost:5000`
- Check firewall settings
- Verify Python and dependencies are installed

#### "Extension not found"
- Reinstall the extension: `scripts/install-vscode-extension.bat`
- Check Node.js and npm are installed
- Verify compilation was successful

#### "No response from agent"
- Check server logs for errors
- Verify agent configuration
- Try different agents

### Debugging

1. **Open Developer Tools**
   - `Help` → `Toggle Developer Tools`
   - Check Console tab for errors

2. **Extension Logs**
   - `Help` → `Toggle Developer Tools`
   - Look for "ZombieCoder" in console output

## 📁 Working with Any File or Folder

### Opening Files
1. **File → Open File** or **File → Open Folder**
2. **Select any file or folder** on your computer
3. **Use ZombieCoder commands** as normal

### Supported File Types
The extension works with all file types that VS Code supports:
- **Programming Languages**: Python, JavaScript, TypeScript, Java, C++, C#, PHP, Ruby, Go, Rust, etc.
- **Web Technologies**: HTML, CSS, SCSS, Vue, React, Angular, etc.
- **Configuration Files**: JSON, YAML, XML, INI, etc.
- **Documentation**: Markdown, Text, etc.
- **And many more...**

### Context-Aware Features
The extension automatically detects:
- **File type** and programming language
- **Workspace path** for project context
- **Selected code** for targeted operations
- **Current file** for comprehensive analysis

## 🎨 Best Practices

### For Code Review
1. **Open the file** you want to review
2. **Press `Ctrl+Shift+R`** for code review
3. **Select appropriate agent** (e.g., "Code Reviewer" for analysis, "Security Expert" for security review)
4. **Review the suggestions** in the generated markdown file

### For Code Generation
1. **Open a file** in the target language
2. **Press `Ctrl+Shift+G`** for code generation
3. **Describe what you want** in natural language
4. **Select appropriate agent** (e.g., "Coder" for general code, "Creative Coder" for innovative solutions)

### For Documentation
1. **Open the code file**
2. **Press `Ctrl+Shift+D`** for documentation generation
3. **Select appropriate agent** (e.g., "Coder" for technical docs, "Learning Assistant" for tutorials)

### For Code Optimization
1. **Open the code file**
2. **Press `Ctrl+Shift+O`** for optimization
3. **Review the optimized code** and explanations

## 🔄 Integration with Other Tools

### Git Integration
- Use ZombieCoder to **generate commit messages**
- **Review code changes** before committing
- **Generate documentation** for new features

### Project Management
- **Analyze project structure** with Business Analyst agent
- **Generate project documentation** with Learning Assistant
- **Review security** with Security Expert

### Learning and Development
- **Explain complex code** with Code Explainer
- **Learn new languages** with Learning Assistant
- **Get creative solutions** with Creative Coder

## 📊 Performance Tips

### For Large Files
- **Use specific selections** rather than analyzing entire large files
- **Break down complex tasks** into smaller requests
- **Use appropriate agents** for specific tasks

### For Multiple Files
- **Analyze files individually** for detailed feedback
- **Use chat feature** for project-wide questions
- **Generate documentation** for each major component

### For Real-time Development
- **Use keyboard shortcuts** for quick access
- **Keep server running** in background
- **Use context menu** for quick fixes

## 🔐 Security Considerations

### Local Processing
- **All processing happens locally** - no data sent to cloud
- **Your code never leaves your machine**
- **No internet dependency** for AI features

### Privacy
- **No logging** of your code or conversations
- **No data collection** by the extension
- **Complete privacy** for your projects

## 🆘 Getting Help

### Documentation
- **Check this guide** for detailed instructions
- **Read the README** in the extension directory
- **Review the main ZombieCoder documentation**

### Community Support
- **Report issues** in the main repository
- **Join the community** for discussions
- **Share your experiences** and tips

### Technical Support
- **Check server logs** for detailed error messages
- **Verify all prerequisites** are installed
- **Test with simple examples** first

## 🎉 Success Stories

### Example Workflows

#### Web Development
1. **Create React component** with Coder agent
2. **Review code quality** with Code Reviewer
3. **Generate documentation** with Learning Assistant
4. **Optimize performance** with Coder agent

#### Python Development
1. **Write Python function** with Coder agent
2. **Add error handling** with Code Fixer
3. **Explain complex logic** with Code Explainer
4. **Generate tests** with Coder agent

#### Documentation
1. **Analyze codebase** with Business Analyst
2. **Generate API docs** with Coder agent
3. **Create tutorials** with Learning Assistant
4. **Review security** with Security Expert

---

**🚀 Enjoy unlimited AI assistance with any file or folder on your computer!**

The ZombieCoder VS Code extension transforms your development experience by providing powerful AI assistance that works with any file or folder, without any cloud dependency. Whether you're working on a small script or a large project, the AI agents are there to help you code better, faster, and more efficiently. 