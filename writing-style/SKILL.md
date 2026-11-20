---
name: writing-style
description: Mechanical rules for William Entriken's written text, starting with capitalization. Use when writing or editing any prose, including READMEs, titles, headings, UI text, comments, and commit messages.
---

# Writing style

## Capitalization

Avoid unnecessary capital letters.

Capital letters are required at the beginning of a sentence or a fragment and for proper nouns. Capital letters may also be used in title case for the text shown inside of a button (follow Apple Human Interface Guidelines). Capital letters must not be used in prose for any other purpose, including emphasis, headings, titles, and ordinary nouns that merely feel important.

Good examples:

- `<title>Welcome to our website</title>`
- `<h1>The first step: do the squiggly thing</h1>`
- `<a href="#" class="btn">Submit Form</a>`

Bad examples:

- `<title>WELCOME TO OUR WEBSITE</title>`
- `<h1>The first step: Do the squiggly thing</h1>`

Quick regex to find violations (a capital letter that is not at the start of a sentence or fragment):

- `m/(?<!^)(?<![.?!#|'"]\s{0,20})(?<![A-Za-z])[A-Z]/` (general case)
- `m/<title>.*[A-Z][^<]+[A-Z]/` (for titles)

## Introductory colons

A colon that introduces a complete sentence is followed by a capital letter, because the text after it is a sentence. A colon that introduces a fragment or a list is followed by lowercase.

Good examples:

- `Warning: Do not go in there!`
- `Note: This function is not thread safe.`
- `You need three things: a hammer, a nail, and a wall.`

Bad examples:

- `Warning: do not go in there!`
- `You need three things: A hammer, a nail, and a wall.`
