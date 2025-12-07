# Contributing to PhishingSecurity

First off, thank you for considering contributing to PhishingSecurity! 🎉 It's people like you that make this project a great tool for online safety.

## 🤔 How Can I Contribute?

### Reporting Bugs 🐛

Before creating bug reports, please check the existing issues as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples to demonstrate the steps**
- **Describe the behavior you observed after following the steps**
- **Explain which behavior you expected to see instead and why**
- **Include screenshots and animated GIFs if possible**

### Suggesting Enhancements 💡

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the suggested enhancement**
- **Provide specific examples to demonstrate the steps**
- **Describe the current behavior and explain which behavior you expected to see instead**
- **Explain why this enhancement would be useful**

### Pull Requests 🚀

- Fill in the required template
- Do not include issue numbers in the PR title
- Include screenshots and animated GIFs in your pull request whenever possible
- Follow the Python and JavaScript style guides
- Include thoughtfully-worded, well-structured tests
- Document new code based on the Documentation Style Guide
- End all files with a newline

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Node.js (for npm scripts)
- Git

### Setting Up Your Development Environment

1. **Fork the repository**
   ```bash
   # Click the "Fork" button on GitHub, then clone your fork
   git clone https://github.com/your-username/PhishingSecurity.git
   cd PhishingSecurity
   ```

2. **Set up remote**
   ```bash
   git remote add upstream https://github.com/original-owner/PhishingSecurity.git
   ```

3. **Create a virtual environment**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If available
   ```

5. **Train the model (if needed)**
   ```bash
   python train.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

### Making Changes

1. **Create a branch**
   ```bash
   git checkout -b feature/amazing-feature
   # or
   git checkout -b bugfix/fix-something
   ```

2. **Make your changes**
   - Write clean, readable code
   - Add comments for complex logic
   - Follow existing code style
   - Add tests for new functionality

3. **Test your changes**
   ```bash
   # Run tests if available
   python -m pytest
   
   # Test the application manually
   python app.py
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add amazing feature"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```

6. **Create a Pull Request**
   - Go to GitHub and create a PR
   - Fill out the PR template
   - Link any related issues

## 📝 Style Guides

### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused
- Use type hints where appropriate

Example:
```python
def extract_url_features(url: str) -> Dict[str, Any]:
    """
    Extract features from URL for phishing detection.
    
    Args:
        url (str): The URL to analyze
        
    Returns:
        Dict[str, Any]: Dictionary containing extracted features
    """
    pass
```

### Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

### Documentation

- Use clear, concise language
- Include code examples when helpful
- Update the README.md if your changes affect usage
- Comment complex algorithms and business logic

## 🎯 Areas for Contribution

We're particularly interested in contributions in these areas:

### High Priority
- 🐛 **Bug fixes** - Help make the application more stable
- 🧪 **Tests** - Improve code coverage and reliability
- 📚 **Documentation** - Better docs help everyone

### Medium Priority
- ⚡ **Performance improvements** - Faster predictions and responses
- 🎨 **UI/UX enhancements** - Better user experience
- 🔧 **Code refactoring** - Cleaner, more maintainable code

### Future Features
- 🧠 **Reinforcement Learning** - Adaptive learning from user feedback
- 📱 **Browser extension** - Real-time protection while browsing
- 📊 **Analytics dashboard** - Better insights into threats
- 🌍 **Internationalization** - Support for multiple languages

## 🏆 Recognition

Contributors will be:
- Listed in our README.md
- Mentioned in release notes for significant contributions
- Given credit in commit messages and pull requests

## 📞 Getting Help

If you need help or have questions:

- 💬 [GitHub Discussions](https://github.com/your-username/PhishingSecurity/discussions)
- 🐛 [GitHub Issues](https://github.com/your-username/PhishingSecurity/issues)
- 📧 Email: your.email@domain.com

## 📜 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

---

Thank you for contributing to PhishingSecurity! 🛡️

*Together, we're making the internet safer for everyone.*