# step-printer

A lightweight Python utility for printing numbered, color-coded terminal steps powered by [Rich](https://github.com).

## Installation

```bash
pip install step-printer
```

## Usage

```python
from step_printer import step, reset_current_step

# Default step (increments counter, blue info color)
step("Initializing application...")

# Custom status colors
step("Configuration loaded", {"status": "success"})
step("Cache miss, fetching fresh data", {"status": "warning"})
step("Failed to connect to secondary server", {"status": "error"})

# Print a message without incrementing the step counter (shows [-])
step("Additional details without a step number", {"with_step": False})

# Reset the counter back to 1
reset_current_step()
step("Starting new workflow")
```

## Configuration Options

Pass an optional dictionary as the second argument to `step(text, config)`:

| Key | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `status` | `str` | `"info"` | Text color preset: `"info"` (blue), `"success"` (green), `"warning"` (yellow), or `"error"` (red). |
| `with_step` | `bool` | `True` | If `True`, displays and increments `[1]`, `[2]`, etc. If `False`, displays `[-]` without incrementing. |

## License

MIT License

Copyright (c) 2026 Yosua Yerikho

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
