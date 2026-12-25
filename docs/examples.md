# Modules and applications

Modules live in [`examples_hw/apps/modules`](../examples_hw/apps/modules):
`aes-ctr`, `fft`, `quantize`, `rle`, `rsa`, `sha256`, `svm`. Each also builds
on its own with `-DEXAMPLE=<module>` (`aes_ctr` for `aes-ctr`).

| Application          | Modules chained        | `EXAMPLE` target      | Pre-built bitstream  |
|----------------------|------------------------|-----------------------|----------------------|
| Audio processing     | fft → quantize → rle   | `audio_processing`    | `audio_ushell_top`   |
| Digital signature    | sha256 → rsa           | `digital_signature`   | `digital_ushell_top` |
| Secure storage       | rle → aes-ctr          | `secure_storage`      | `secure_ushell_top`  |
| Signed compression   | rle → rsa              | `signed_compression`  | `signed_ushell_top`  |
| Speech recognition   | fft → svm              | `speech_recognition`  | `speech_ushell_top`  |

Each application also has a `<name>_monolithic` target (bitstreams
`*_mono_top`), and [`bitstreams/`](../bitstreams/) carries the corresponding
Coyote-baseline builds (`*_coyote_top`). The baseline sources are on the
[`baseline` branch](https://github.com/TUM-DSE/microShell/tree/baseline).

## A complete example

A digital-signature accelerator — SHA-256 feeding RSA, each in its own vFPGA —
condensed from [`examples_sw/apps/digital_signature`](../examples_sw/apps/digital_signature/main.cpp):

```cpp
#include "ushell.hpp"
using namespace ushell;

Dataflow sign("digital_signature");

Task& sha256 = sign.add_task("sha256_task", "processing");
Task& rsa    = sign.add_task("rsa_task",    "processing");

Buffer& input     = sign.add_buffer(max_size,             "input_buffer");
Buffer& hash      = sign.add_buffer(SHA256_DIGEST_LENGTH, "hash_buffer");
Buffer& signature = sign.add_buffer(RSA_OUTPUT_SIZE,      "signature_buffer");

sign.to(input, sha256.in)
    .to(sha256.out, hash)
    .to(hash, rsa.in)
    .to(rsa.out, signature);

if (!sign.check()) return EXIT_FAILURE;
sign.execute(size);
```

The low-level interface underneath — setting routes with `cThread::ioSwitch()`
and memory capabilities with `cThread::memCap()` — is shown in
[`examples_sw/apps/pipeline`](../examples_sw/apps/pipeline/main.cpp).
