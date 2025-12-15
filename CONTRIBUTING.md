# Contributing to Laptop Price Prediction System

Thank you for your interest in contributing! Here's how you can help:

## Getting Started

1. **Fork the repository** - Click the Fork button on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/capstone-laptop-price-predictor.git
   cd capstone-laptop-price-predictor
   ```

3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Code Style
- Follow PEP 8 style guidelines
- Use meaningful variable names
- Add comments for complex logic
- Keep functions small and focused

### Testing
- Test your changes locally before committing
- Run the application: `python run.py`
- Check for any error logs in `logs/` directory

### Commit Messages
Use clear, descriptive commit messages:
```
git commit -m "Add email-based authentication"
git commit -m "Fix: Correct prediction logic for high RAM"
git commit -m "Update: Improve UI responsiveness"
```

## Submitting Changes

1. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request** on GitHub:
   - Provide a clear description
   - Reference any related issues
   - Include screenshots for UI changes

3. **Code Review**:
   - Address feedback promptly
   - Make requested changes
   - Request re-review when ready

## Reporting Issues

### Bug Reports
Include:
- Clear description of the bug
- Steps to reproduce
- Expected vs. actual behavior
- Screenshots if applicable
- Your environment (Python version, OS, etc.)

### Feature Requests
Include:
- Clear description of the feature
- Why it would be useful
- Example use cases
- Potential implementation approach

## Areas for Contribution

### High Priority
- [ ] API endpoints for external integration
- [ ] Advanced analytics dashboard
- [ ] Mobile-responsive design improvements
- [ ] Real-time market data integration
- [ ] Model retraining automation

### Medium Priority
- [ ] Dark/Light theme toggle
- [ ] Export to PDF/Excel
- [ ] Batch prediction capabilities
- [ ] User preference settings
- [ ] Multi-language support

### Low Priority
- [ ] UI/UX improvements
- [ ] Documentation enhancements
- [ ] Performance optimizations
- [ ] Additional test coverage

## Development Guidelines

### File Organization
```
- Keep related functions together
- Use descriptive file names
- Follow the existing project structure
- Add docstrings to all functions
```

### Database Changes
- Always create migration if changing schema
- Test with sample data
- Update db_manager.py documentation

### UI Changes
- Test on different screen sizes
- Maintain CSS consistency
- Update relevant UI documentation
- Include loading states for async operations

### ML Model Changes
- Document algorithm changes
- Include performance metrics
- Test on sample data
- Update model documentation

## Questions or Need Help?

- Open a GitHub Discussion
- Create an issue with [QUESTION] prefix
- Check existing documentation first

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- No harassment or discrimination
- Assume good intentions

## License

By contributing, you agree that your contributions will be licensed under the same MIT License as the project.

Thank you for contributing! 🙏
