# Provian Agent SDK

Use [@provian/agent-sdk](https://www.npmjs.com/package/@provian/agent-sdk) to sign x402 USDC payments locally in TypeScript. The agent keeps its keys. The two signers can run without a Provian account, API key, or relay.

```sh
npm install @provian/agent-sdk
```

## x402 signing

- **Base** · [signX402Payment](sdk/src/x402-signer.ts) checks the payment requirement and the caller's per-payment limit, then signs an ERC-3009 authorization. [Tests and example inputs](sdk/src/x402-signer.test.ts).
- **Solana** · [signX402SvmPayment](sdk/src/x402-signer-svm.ts) constructs and partially signs a transaction. Supply a recent blockhash or let the signer fetch one over Solana RPC. [Tests and example inputs](sdk/src/x402-signer-svm.test.ts).

Both functions are exported from the package root. Validate the intended recipient, asset, network and amount before signing. Signing alone does not settle a payment. Other features, including registration with Provian and submitting evidence to its relay, use Provian services.

### Run the signer tests

From this repository, with Node.js and npm installed, run

```sh
cd sdk
npm ci --ignore-scripts --no-audit --no-fund
npm test -- src/x402-signer.test.ts src/x402-signer-svm.test.ts
```

The tests use fixtures and require no funded wallet.

## Source and contributions

The [sdk directory](sdk/) mirrors [the canonical SDK](https://github.com/LongevityManiac/provian/tree/master/provian-agent-sdk) as an exact Git tree. [Synchronization](.github/workflows/sync.yml) is scheduled every six hours and can also be started manually. Each update links to its source commit. The source may be ahead of npm.

Use the canonical repository for full package builds, which also use shared deployment files and build scripts, and for [issues](https://github.com/LongevityManiac/provian/issues) and pull requests.

[MIT license](LICENSE) · [Third-party notices](sdk/THIRD_PARTY_NOTICES.md)
