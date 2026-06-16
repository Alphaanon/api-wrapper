# Portfolio Project 1: REST API Integration Tool

## Overview
Build a reusable Python library for wrapping external REST APIs with authentication, error handling, and retry logic.

## Requirements
- [ ] Implement OAuth2.0 Bearer token authentication
- [ ] Add exponential backoff retry mechanism (max 3 retries)
- [ ] Handle rate limiting responses gracefully
- [ ] Include request/response logging for debugging
- [ ] Type hints for all public functions
- [ ] Comprehensive docstrings with examples

## Suggested Target APIs to Wrap
1. **CoinGecko Crypto API** - Free, no auth required initially
2. **GitHub REST API** - OAuth personal access token
3. **OpenWeatherMap API** - Simple API key authentication

## Deliverables
- `api_wrapper.py` - Core library with base classes and utilities
- `examples/coin_gecko_client.py` - Working example fetching crypto prices
- `tests/test_api_wrapper.py` - Unit tests mocking responses
- `README.md` - Documentation with usage examples

## Success Criteria
- Library works with 2+ different APIs without modification to core logic
- All error cases handled (network failure, auth failure, rate limit)
- GitHub repository has working demo + complete documentation
