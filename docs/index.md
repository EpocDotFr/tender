# Introduction

A [Gemini](https://geminiprotocol.net/) (the protocol) low-level client, implemented in Python.

!!! tip

    See also: [Harbor](https://epocdotfr.github.io/harbor/), the accompanying server; and
    [Wayfarer](https://epocdotfr.github.io/wayfarer/), the accompanying
    [TUI](https://en.wikipedia.org/wiki/Text-based_user_interface) client.

## Features

  - Send Gemini requests
    - Supports client SSL certificates
  - Receive Gemini responses
    - Inspect responses
    - Automatic Gemtext parsing
  - Automatic `gemini` scheme registration in [urllib.parse][] (will make functions like [urllib.parse.urljoin][] work as expected)

## Planned features

  - [TOFU](https://en.wikipedia.org/wiki/Trust_on_first_use) handling facilities
  - Support for [subscriptions](https://geminiprotocol.net/docs/companion/subscription.gmi)
  - Support for [robots.txt](https://geminiprotocol.net/docs/companion/robots.gmi)
  - Support for streamed body reading (gemtext parsing as well)
