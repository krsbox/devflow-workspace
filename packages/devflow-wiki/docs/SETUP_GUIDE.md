# DevFlow Wiki Setup Guide

Complete guide to setting up the DevFlow Intelligence Wiki locally and deploying it.

---

## Quick Setup

### 1. Install Dependencies

```bash
cd devflow-wiki
pip install -r requirements.txt
```

### 2. Serve Locally

```bash
mkdocs serve
```

Open browser to: http://127.0.0.1:8000

### 3. Build Static Site

```bash
mkdocs build
```

Output in `site/` directory.

---

## Directory Structure Setup

### Create All Directories

```bash
# Create main structure
mkdir -p docs/{getting-started,core-concepts,components,guides,api-reference,tutorials,reference,best-practices,troubleshooting,contributing,about}

# Create assets
mkdir -p docs/{stylesheets,javascripts,assets}

# Create GitHub workflows
mkdir -p .github/workflows
```

### Create Index Files

```bash
# Create index.md for each section
for dir in getting-started core-concepts components guides api-reference tutorials reference best-practices troubleshooting contributing about; do
  touch docs/$dir/index.md
done
```

---

## Content Population

### Priority 1: Essential Pages (Complete First)

1. **Getting Started**
   - [x] index.md
   - [x] installation.md
   - [x] quick-start.md
   - [ ] configuration.md
   - [ ] first-project.md

2. **Core Concepts**
   - [ ] index.md
   - [ ] progressive-build.md
   - [ ] confidence-scoring.md
   - [ ] safety-checks.md
   - [ ] learning-system.md
   - [ ] architecture.md

3. **Components**
   - [ ] index.md
   - [ ] safety-checker.md
   - [ ] preflight-checker.md
   - [ ] knowledge-base.md
   - [ ] learner.md
   - [ ] smart-git-add.md

### Priority 2: Reference Documentation

4. **API Reference**
   - [ ] index.md
   - [ ] safety-checks-api.md
   - [ ] preflight-api.md
   - [ ] knowledge-base-api.md
   - [ ] learner-api.md
   - [ ] git-integration-api.md

5. **Troubleshooting**
   - [ ] index.md
   - [ ] common-issues.md
   - [ ] error-messages.md
   - [ ] debugging.md
   - [ ] faq.md

### Priority 3: Advanced Content

6. **Guides & Tutorials**
7. **Best Practices**
8. **Contributing**
9. **About**

---

## Content Migration

### From Existing Documentation

```bash
# Copy from DevFlow Intelligence docs
cp /path/to/devflow-intelligence/docs/COMPREHENSIVE_SYSTEM_DOCUMENTATION.md \
   docs/core-concepts/architecture.md

cp /path/to/devflow-intelligence/docs/TECHNICAL_DEEP_DIVE.md \
   docs/api-reference/

cp /path/to/devflow-intelligence/docs/PROGRESSIVE_BUILD_METHODOLOGY.md \
   docs/core-concepts/progressive-build.md
```

### Convert to MkDocs Format

1. **Add Front Matter** (optional)
2. **Fix Internal Links**: Change relative paths
3. **Add Navigation**: Update mkdocs.yml
4. **Test Locally**: Verify all links work

---

## Customization

### Theme Colors

Edit `mkdocs.yml`:

```yaml
theme:
  palette:
    primary: indigo  # Change to your color
    accent: indigo   # Change to your color
```

### Custom CSS

Create `docs/stylesheets/extra.css`:

```css
/* Custom styles */
:root {
  --md-primary-fg-color: #3f51b5;
  --md-accent-fg-color: #3f51b5;
}

.md-header {
  background-color: var(--md-primary-fg-color);
}
```

### Custom JavaScript

Create `docs/javascripts/extra.js`:

```javascript
// Custom JavaScript
document.addEventListener('DOMContentLoaded', function() {
  console.log('DevFlow Wiki loaded');
});
```

---

## Search Configuration

### Enable Advanced Search

Edit `mkdocs.yml`:

```yaml
plugins:
  - search:
      lang: en
      separator: '[\s\-\.]+'
      prebuild_index: true
      indexing: 'full'  # Index all content
```

### Search Optimization Tips

1. **Use Keywords**: Include common search terms
2. **Add Synonyms**: Mention alternative terms
3. **Cross-Reference**: Link related pages
4. **Update Regularly**: Keep content current

---

## Deployment Options

### Option 1: GitHub Pages (Recommended)

```bash
# Deploy to gh-pages branch
mkdocs gh-deploy

# Automatic deployment via GitHub Actions
# (Already configured in .github/workflows/docs.yml)
```

### Option 2: Netlify

1. Connect GitHub repository
2. Build command: `mkdocs build`
3. Publish directory: `site/`
4. Deploy!

### Option 3: Custom Server

```bash
# Build static site
mkdocs build

# Copy to server
rsync -av site/ user@server:/var/www/docs/

# Or use SCP
scp -r site/* user@server:/var/www/docs/
```

### Option 4: Docker

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /docs

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["mkdocs", "serve", "--dev-addr=0.0.0.0:8000"]
```

Build and run:

```bash
docker build -t devflow-wiki .
docker run -p 8000:8000 devflow-wiki
```

---

## Version Management

### Using Mike for Versions

```bash
# Install mike
pip install mike

# Deploy version
mike deploy 1.0 latest --update-aliases

# Set default version
mike set-default latest

# List versions
mike list

# Deploy to GitHub Pages
mike deploy --push 1.0 latest
```

### Version Selector

Automatically added to site with mike. Users can switch between versions.

---

## Analytics Setup

### Google Analytics

Edit `mkdocs.yml`:

```yaml
extra:
  analytics:
    provider: google
    property: G-XXXXXXXXXX  # Your GA4 property
```

### Custom Analytics

Create `docs/javascripts/analytics.js`:

```javascript
// Custom analytics tracking
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-XXXXXXXXXX');
```

---

## Testing

### Local Testing

```bash
# Serve and test
mkdocs serve

# Test in different browsers
# Test on mobile devices
# Test search functionality
# Test all links
```

### Build Testing

```bash
# Build with strict mode (fails on warnings)
mkdocs build --strict

# Check for broken links
mkdocs build --strict 2>&1 | grep -i "warning\|error"
```

### Automated Testing

Create `.github/workflows/test.yml`:

```yaml
name: Test Documentation

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: mkdocs build --strict
```

---

## Maintenance

### Regular Tasks

- [ ] Update content weekly
- [ ] Fix broken links monthly
- [ ] Review analytics monthly
- [ ] Update dependencies quarterly
- [ ] Refresh screenshots as needed

### Content Review Checklist

- [ ] Spelling and grammar
- [ ] Code examples tested
- [ ] Links verified
- [ ] Images optimized
- [ ] Search keywords included
- [ ] Mobile tested
- [ ] Accessibility checked

---

## Troubleshooting

### Build Errors

```bash
# Clear cache
rm -rf site/

# Rebuild
mkdocs build --clean
```

### Plugin Errors

```bash
# Update plugins
pip install --upgrade -r requirements.txt

# Check plugin compatibility
mkdocs --version
```

### Search Not Working

```bash
# Rebuild search index
mkdocs build --clean

# Check search plugin config in mkdocs.yml
```

---

## Resources

- **[MkDocs Documentation](https://www.mkdocs.org/)**
- **[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)**
- **[Markdown Guide](https://www.markdownguide.org/)**
- **[Mermaid Diagrams](https://mermaid.js.org/)**

---

**Setup Status**: ✅ Complete  
**Ready for**: Content population  
**Next**: Begin writing documentation pages
