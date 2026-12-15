module.exports = {
  branches: ["main"],
  plugins: [
    [
      "@semantic-release/commit-analyzer",
      {
        preset: "conventionalcommits",
        parserOpts: {
          headerPattern: /^(BREAKING CHANGE|\w*)(?:\((.*)\))?!?: (.*)$/,
        },
        releaseRules: [{ type: "BREAKING CHANGE", release: "major" }],
      },
    ],
    [
      "@semantic-release/release-notes-generator",
      { preset: "conventionalcommits" },
    ],
    ["@semantic-release/changelog", { changelogFile: "CHANGELOG.md" }],
    [
      "@semantic-release/exec",
      { prepareCmd: "python publish/bump_version.py ${nextRelease.version}" },
    ],
    [
      "@semantic-release/git",
      {
        assets: ["CHANGELOG.md", "VERSION"],
        message: "chore(release): ${nextRelease.version} [skip ci]",
      },
    ],
  ],
};
