# 🤝 Contributing to Recycle Bin Forensics MCP

Thank you for your interest in contributing! This project welcomes contributions from the community.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Windows OS (for testing Recycle Bin functionality)
- Git
- Basic understanding of digital forensics concepts

### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/recycle-bin-forensics-mcp.git
   cd recycle-bin-forensics-mcp
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If available
   ```

4. **Run tests**
   ```bash
   python test_server.py
   python verify_setup.py
   ```

## 🔧 Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose

### Testing
- Add tests for new functionality
- Ensure all existing tests pass
- Test with real Recycle Bin data when possible
- Include edge case testing

### Documentation
- Update README.md for new features
- Add docstrings to new functions
- Update INSTALLATION.md if setup changes
- Include usage examples

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment Information**
   - Python version
   - Windows version
   - MCP client (Kiro, Claude Desktop, etc.)

2. **Steps to Reproduce**
   - Clear, numbered steps
   - Expected vs actual behavior
   - Error messages (full stack trace)

3. **Additional Context**
   - Screenshots if applicable
   - Sample data (anonymized)
   - Configuration files (sanitized)

## 💡 Feature Requests

For new features, please provide:

1. **Use Case Description**
   - What problem does this solve?
   - Who would benefit?
   - How would it be used?

2. **Proposed Solution**
   - High-level approach
   - Alternative solutions considered
   - Implementation complexity estimate

3. **Forensic Relevance**
   - How does this enhance forensic capabilities?
   - Does it follow forensic best practices?
   - Any security considerations?

## 🔄 Pull Request Process

1. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Your Changes**
   - Follow coding standards
   - Add tests for new functionality
   - Update documentation

3. **Test Thoroughly**
   ```bash
   python test_server.py
   python test_mcp_simple.py
   python verify_setup.py
   ```

4. **Commit with Clear Messages**
   ```bash
   git commit -m "Add: New forensic timeline visualization feature"
   ```

5. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **PR Requirements**
   - Clear description of changes
   - Link to related issues
   - Screenshots for UI changes
   - Test results

## 🏗️ Areas for Contribution

### High Priority
- **Cross-platform support** (Linux, macOS trash analysis)
- **Performance optimization** for large Recycle Bins
- **Additional file format support** (compressed files, etc.)
- **Enhanced error handling** and logging

### Medium Priority
- **Visualization tools** (timeline graphs, file type charts)
- **Batch processing** capabilities
- **Integration tests** with different MCP clients
- **Documentation improvements**

### Low Priority
- **GUI interface** for standalone use
- **Plugin system** for custom analyzers
- **Cloud storage integration**
- **Mobile device support**

## 🧪 Testing Guidelines

### Test Categories

1. **Unit Tests** - Individual function testing
2. **Integration Tests** - MCP protocol testing
3. **System Tests** - Real Recycle Bin analysis
4. **Edge Case Tests** - Error conditions, empty bins

### Test Data
- Use anonymized, synthetic test data
- Never commit real personal data
- Include various file types and sizes
- Test with different Windows versions

## 📋 Code Review Checklist

Before submitting:

- [ ] Code follows PEP 8 style guidelines
- [ ] All functions have docstrings
- [ ] Tests added for new functionality
- [ ] All tests pass
- [ ] Documentation updated
- [ ] No hardcoded paths or credentials
- [ ] Error handling implemented
- [ ] Forensic best practices followed

## 🏆 Recognition

Contributors will be:
- Listed in the README.md contributors section
- Mentioned in release notes
- Given credit in commit messages
- Invited to join the maintainer team (for significant contributions)

## 📞 Getting Help

- **Questions**: Open a GitHub Discussion
- **Issues**: Create a GitHub Issue
- **Chat**: Join our community discussions
- **Email**: Contact maintainers directly

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for helping make digital forensics more accessible! 🙏**