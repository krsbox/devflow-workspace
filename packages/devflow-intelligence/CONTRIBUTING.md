# Contributing to DevFlow Intelligence

Thank you for your interest in contributing to DevFlow Intelligence!

## 🏗️ Progressive Build Methodology

This project is built using a unique **Progressive Extraction & Validation** methodology:

1. **Extract**: Ideas are extracted from proven existing projects
2. **Score**: Each idea is confidence-scored (0-100%)
3. **Validate**: Only ideas with ≥85% confidence are implemented
4. **Build**: Components are built one at a time
5. **Test**: Comprehensive testing before integration
6. **Document**: Full documentation for each component

## 🎯 How to Contribute

### For New Features

1. **Check the Progressive Build Plan**
   - See `PROGRESSIVE_BUILD_PLAN.md` for planned features
   - Verify the feature isn't already in progress

2. **Propose with Confidence Score**
   - Provide evidence from existing projects
   - Calculate confidence score using our criteria
   - Minimum 85% confidence required

3. **Follow the Step Process**
   - Extract: Document existing implementations
   - Score: Calculate and justify confidence
   - Design: Create component design
   - Build: Implement with tests
   - Validate: Ensure all criteria met

### For Bug Fixes

1. **Report the Issue**
   - Describe the bug clearly
   - Provide reproduction steps
   - Include system information

2. **Fix with Tests**
   - Write a failing test first
   - Fix the bug
   - Ensure test passes
   - Add regression test

### For Documentation

1. **Keep It Current**
   - Update docs with code changes
   - Follow existing documentation structure
   - Include examples

2. **Confidence Scores**
   - Document confidence scores for decisions
   - Cite source projects
   - Explain rationale

## 📋 Development Setup

```bash
# Clone the repository
git clone https://github.com/devflow/devflow-intelligence.git
cd devflow-intelligence

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linters
black src/ tests/
ruff check src/ tests/
mypy src/
```

## ✅ Code Quality Standards

### Python Code Style
- Follow PEP 8
- Use Black for formatting (line length: 100)
- Use Ruff for linting
- Use MyPy for type checking
- Minimum 80% test coverage

### Testing Requirements
- Unit tests for all new code
- Integration tests for components
- E2E tests for workflows
- All tests must pass

### Documentation Requirements
- Docstrings for all public functions/classes
- Type hints for all function signatures
- README updates for new features
- API documentation for public interfaces

## 🔍 Confidence Scoring Criteria

When proposing new features, calculate confidence using:

| Criteria | Weight | How to Score |
|----------|--------|--------------|
| Frequency (used in multiple projects) | 30% | Count projects using it |
| Code Quality | 15% | Review implementation quality |
| Documentation | 10% | Check if well-documented |
| Testing | 10% | Verify test coverage |
| Production Use | 15% | Confirm production usage |
| No Known Issues | Variable | Penalty for known problems |
| Iteration Validation | 10% | Multiple review iterations |

**Minimum Score**: 85% for Gold Tier acceptance

## 📝 Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Test additions/changes
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `chore`: Maintenance tasks

**Example**:
```
feat(kb): Add knowledge base query interface

Implement query interface for knowledge base with support for:
- Pattern matching
- Similarity search
- Confidence filtering

Confidence Score: 92% (Gold Tier)
Source: fast-review-tool, dev-refactor

Closes #123
```

## 🚀 Pull Request Process

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Follow code quality standards
   - Add tests
   - Update documentation

3. **Run Quality Checks**
   ```bash
   make test
   make lint
   make type-check
   ```

4. **Submit PR**
   - Fill out PR template
   - Include confidence score
   - Reference related issues
   - Request review

5. **Address Feedback**
   - Respond to review comments
   - Make requested changes
   - Re-request review

6. **Merge**
   - Squash commits if needed
   - Update CHANGELOG.md
   - Delete feature branch

## 🎯 Progressive Build Steps

Current progress: **Step 1/20 Complete**

See `PROGRESSIVE_BUILD_PLAN.md` for:
- Completed steps
- Current step details
- Upcoming steps
- Timeline estimates

## 💡 Ideas and Suggestions

Have an idea? Great!

1. **Check Existing Projects**
   - Review the 11 source projects
   - Find similar implementations
   - Document what you find

2. **Calculate Confidence**
   - Use our scoring criteria
   - Aim for ≥85% confidence
   - Document your calculation

3. **Open an Issue**
   - Use "Feature Proposal" template
   - Include confidence score
   - Provide evidence

4. **Discuss**
   - Engage in discussion
   - Refine the proposal
   - Get community feedback

## 🤝 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Assume good intentions
- Help others learn

## 📞 Getting Help

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Documentation**: `/docs` directory
- **Examples**: `/docs/guides` directory

## 🙏 Recognition

Contributors are recognized in:
- CHANGELOG.md
- README.md acknowledgments
- GitHub contributors page

Thank you for contributing to DevFlow Intelligence!

---

**Remember**: Every contribution should be:
- ✅ Confidence-scored
- ✅ Well-tested
- ✅ Fully documented
- ✅ Validated before merge
