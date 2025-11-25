# Contributing to Intrusion Detection Research

Thank you for your interest in contributing to this research project! We welcome contributions from the community.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Your environment (Python version, OS, etc.)
- Error messages or logs

### Suggesting Enhancements

For feature requests or enhancements:
- Describe the enhancement in detail
- Explain why it would be useful
- Provide examples if possible

### Adding New Features

1. **Fork the repository**
2. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes:**
   - Follow existing code style
   - Add docstrings to functions
   - Update documentation if needed
4. **Test your changes:**
   ```bash
   python code/reproduce_experiment_a.py
   python code/reproduce_experiment_b.py
   ```
5. **Commit with clear message:**
   ```bash
   git commit -m "Add feature: description"
   ```
6. **Push and create pull request**

### Code Style Guidelines

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Include docstrings for functions and classes
- Keep functions focused and modular

### Documentation

When adding new features:
- Update README.md if user-facing
- Add docstrings to all new functions
- Update CHANGELOG.md with your changes
- Add examples to notebooks if applicable

### Testing

- Test your changes on both Experiment A and B
- Ensure results match expected values
- Check that visualizations generate correctly
- Verify new dependencies are added to requirements.txt

## Priority Areas for Contributions

We especially welcome contributions in these areas:

### 1. New Attack Types
- Add diverse attack scenarios (DoS, reconnaissance, data exfiltration)
- Provide labeled PCAP files or flow CSVs
- Document attack parameters and characteristics

### 2. Telemetry Integration
- Implement time-synchronized telemetry extraction
- Add support for additional sensor types
- Create alignment algorithms for real-time data

### 3. Model Improvements
- Implement data augmentation (SMOTE, ADASYN, GANs)
- Add few-shot learning approaches
- Optimize hyperparameters
- Reduce overfitting

### 4. Deployment Tools
- Create Docker containerization
- Add real-time detection scripts
- Implement monitoring dashboards
- Add deployment documentation

### 5. Documentation
- Improve tutorials and examples
- Add more detailed explanations
- Create video walkthroughs
- Translate documentation

## Questions?

Contact the maintainers:
- Email: [samchaturvedi99@gmail.com]
- GitHub Issues: [Link to issues]

## Code of Conduct

Be respectful and constructive in all interactions.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
