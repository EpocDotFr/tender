# Introduction

A [Gemini](https://geminiprotocol.net/) (the protocol) low-level client, implemented in Python.

## Features

  - Send Gemini requests
    - Supports custom SSL certificates
  - Receive Gemini responses
    - Inspect responses
    - Automatic Gemtext parsing
    - Automatic `gemini` protocol registration in `urllib.parse`

## Planned features

  - [TOFU](https://en.wikipedia.org/wiki/Trust_on_first_use) handling facilities
  - Support for [subscriptions](https://geminiprotocol.net/docs/companion/subscription.gmi)
  - Support for [robots.txt](https://geminiprotocol.net/docs/companion/robots.gmi)
  - Support for streamed body reading (gemtext parsing as well)
