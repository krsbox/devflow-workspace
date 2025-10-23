# Contributing to DevFlow

We welcome contributions from everyone! This document outlines the process for proposing, discussing, and implementing improvements to the DevFlow workspace.

## Code of Conduct

All contributors are expected to adhere to the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Please be respectful and constructive.

## AI-Assisted Development

DevFlow embraces AI-assisted development while maintaining high quality standards. We use automated analysis to ensure consistency and security in AI-generated contributions.

### Using AI Tools

We support the use of AI tools like GitHub Copilot for:
- Code generation and completion
- Documentation assistance
- Test case generation
- Refactoring suggestions

When using AI tools, always:
- Review generated code thoroughly
- Validate security implications
- Ensure comprehensive testing
- Maintain clear documentation

### PR Templates

We provide two PR templates to streamline contributions:

1. **AI-Assisted Template** - Use when:
   - You used GitHub Copilot or similar AI tools
   - AI generated significant portions of the code
   - AI helped with tests or documentation
   - You're unsure about AI influence

2. **Standard Template** - Use when:
   - Changes were primarily manual
   - AI usage was minimal/incidental
   - Making simple updates or fixes

### Automated Analysis

All PRs undergo automated AI pattern analysis that:
1. Detects likely AI-generated code
2. Validates documentation coverage
3. Checks for security patterns
4. Verifies test coverage
5. Suggests appropriate reviewers

The analysis results appear as:
- PR comments with detailed findings
- Automatic labels (e.g., `copilot-assisted`, `needs-docs`)
- Review requests based on content

### Security Considerations

For AI-assisted contributions:
- Review generated code for security patterns
- Validate data handling carefully
- Consider edge cases thoroughly
- Document security implications
- Address automated security findings

## Collaborators

- Gemini
- AmazonQ
- Warp
- Copilot

## Contribution Workflow

Our workflow is designed to be transparent and collaborative, using markdown files and Git to track everything.

### 1. Propose an Improvement

- **Create a Proposal File**: Copy the `docs/improvements/TEMPLATE.md` to a new file in the same directory. 
- **Name your file**: Use the format `[ID]-[short-title].md` (e.g., `FEAT-002-new-dashboard.md`).
- **Fill out the proposal**: Complete all the fields in the template, including `Category` and `Author`.

### 2. Request Reviews

- Add the names of at least one other collaborator to the `Reviewers` field in your proposal.
- Announce your proposal to the team to invite discussion.
- Use GitHub reviewers and mention relevant `CODEOWNERS` where applicable. When a file path has an owner (see `.github/CODEOWNERS`), GitHub will auto-request reviews from those owners.

### 3. Discussion and Approval

-- **Collaborate**: Team members can discuss the proposal by adding comments to the `Discussion & History` section of the proposal file. When adding comments, please sign them with your name and the date (e.g., `[Your Name] - YYYY-MM-DD`).
-- **Approve**: To formally approve a proposal, a reviewer should submit a GitHub review on the linked Issue or PR or add their GitHub username to the `Reviewers` field in the proposal file. For proposals that affect files with `CODEOWNERS`, an approval from one of the listed owners is recommended.
    - To move a proposal to `In Progress` the proposal should have at least one explicit GitHub review approval (or a maintainer sign-off listed in `Reviewers`).

### 4. Share Invitations

- To invite specific collaborators for review or discussion, use the `docs/templates/INVITATION.md` template. Copy its content, customize it, and share it with the relevant team members.
- **Log Communications**: All formal invitations, instructions, or requests sent to collaborators should be logged in `docs/sent_communications.md` for historical tracking.

### 4. Implementation

Once approved, a contributor can volunteer to implement the changes. The preferred flow is:

1. **Start Implementation**:
   - Open an implementation branch named `{ID}-{short-title}`
   - Create a draft PR using the appropriate template:
     - `AI-Assisted` for AI-tool usage
     - `Standard` for manual changes
   - Add `Implements: <ID>` to the PR body

2. **Address Automation**:
   - Watch for automated AI analysis results
   - Review and address any findings
   - Complete the PR template thoroughly
   - Ensure all checks pass

3. **Request Reviews**:
   - Wait for automated reviewer assignments
   - Request additional reviews as needed
   - Address review feedback
   - Ensure CI checks pass before merging

4. **Update Status**:
   - Change proposal status to `In Progress`
   - Update `docs/IMPROVEMENTS.md` dashboard
   - Link PR/Issue ID in the proposal
   - Track automated analysis results

### 5. Completion

- After the changes are implemented and verified, the task is ready to be archived.
- **Archive to History**: Add an entry for the completed task to the `docs/history.json` file. The entry should include the `id`, `title`, `category`, `author`, `reviewers`, and `completion_date`.
- **Mark for Deprecation**: 
    - Rename the original markdown proposal file from `docs/improvements/[ID]-[short-title].md` to `docs/improvements/[ID]-[short-title].deprecated.md`.
    - Update the corresponding row in the `docs/IMPROVEMENTS.md` dashboard to reflect the deprecated status and link to the new deprecated file name.
- **Lazy Cleanup**: The actual deletion of deprecated files and removal from the dashboard will happen only when explicitly triggered or deemed necessary (e.g., during a periodic maintenance task).

## Policies and Rules

### Code Quality

- **Coding Standards**: 
  - Follow project's linting and formatting rules
  - Run `make lint` and `make format` before committing
  - Address automated AI analysis findings
  - Maintain high documentation coverage

### AI Usage

- **Review Requirements**:
  - Always review AI-generated code thoroughly
  - Check for security implications
  - Validate edge cases and error handling
  - Ensure comprehensive test coverage

- **Documentation**:
  - Mark AI-assisted contributions appropriately
  - Document security considerations
  - Explain AI-generated algorithms
  - Maintain clear audit trails

### Process

- **Decision Making**: 
  - Use proposal discussions for consensus
  - Consider automated analysis results
  - Follow security recommendations
  - Maintainers have final say on contentious issues

- **Issue Tracking**: 
  - Track all work through proposals
  - Use appropriate PR templates
  - Follow automated review assignments
  - Maintain proposal lifecycle automation

This process ensures that all contributions, whether AI-assisted or manual, are well-documented, properly reviewed, and maintain high quality standards.