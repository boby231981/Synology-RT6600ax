![Just4IT — Synology SRM Packages for RT6600ax](assets/header.svg)

[**Packages**](#packages) · [Installation](#installation) · [Updates](#updates) · [Report a problem](#support) · [Support development ↗](https://paypal.me/boby231981)

Independent router software by **Florin Ciobanu · Just4IT**. Choose a package below to see its supported models, release notes and installation guide.

## Packages

<!-- catalog:start -->

**2 projects** · 3 SPK downloads across the releases shown

### <img src="assets/reverse-proxy.png" width="36" alt=""> [Reverse Proxy Pro Community](https://github.com/boby231981/SRM-Reverse-Proxy-Pro)

Advanced HTTPS reverse proxy for Synology Router Manager with WebSocket support, traffic monitoring, certificate management and client access control.

**RT6600ax** · SRM 1.3 · Cypress ARM64 · Unsigned preview, hardware validation pending

Community preview **v1.4.0-0006** · 30 Dec 2026 · 2 SPK downloads

[**Download SPK ↓**](https://github.com/boby231981/SRM-Reverse-Proxy-Pro/releases/download/v1.4.0-0006/ReverseProxyProCommunity-1.4.0-cypress.spk) · [Checksums](https://github.com/boby231981/SRM-Reverse-Proxy-Pro/releases/download/v1.4.0-0006/SHA256SUMS.txt) · [Release notes](https://github.com/boby231981/SRM-Reverse-Proxy-Pro/releases/tag/v1.4.0-0006) · [All versions](https://github.com/boby231981/SRM-Reverse-Proxy-Pro/releases) · [Issues](https://github.com/boby231981/SRM-Reverse-Proxy-Pro/issues)

### [Router Monitor](https://github.com/boby231981/SRM-Router-Monitor)

Live system and traffic charts, WAN health, DNS diagnostics and manual router-side LibreSpeed tests for Synology RT6600ax.

Release **v1.6.1-0002** · 30 Dec 2026 · 1 SPK downloads

[**Download SPK ↓**](https://github.com/boby231981/SRM-Router-Monitor/releases/download/v1.6.1-0002/SRMRouterMonitorCommunity-1.6.1-cypress.spk) · [Checksums](https://github.com/boby231981/SRM-Router-Monitor/releases/download/v1.6.1-0002/SHA256SUMS.txt) · [Release notes](https://github.com/boby231981/SRM-Router-Monitor/releases/tag/v1.6.1-0002) · [All versions](https://github.com/boby231981/SRM-Router-Monitor/releases) · [Issues](https://github.com/boby231981/SRM-Router-Monitor/issues)

<!-- catalog:end -->

## Installation

1. **Check compatibility.** Match the router model, SRM build and architecture to the package documentation. Back up your SRM settings.
2. **Verify the installer.** Download the matching SPK and checksum when available. Compare the SHA-256 digest before installing.
3. **Install on the LAN.** Use **Package Center → Manual Install** if SRM permits the package. Review the permissions and test locally before allowing external access.

<details>
<summary>Verify an SPK in Windows PowerShell</summary>

Open PowerShell in your downloads folder. Substitute the exact filename and compare the result with the release checksum.

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath ".\your-package.spk"
~~~

</details>

## Updates

Each project publishes its own releases. On its GitHub page, choose **Watch → Custom → Releases** for notifications. This catalog refreshes daily and links directly to the project releases. It does not install software or update your router.

## Support

Open an issue in the affected project with your router model, SRM build, package version and steps to reproduce the problem. Remove network addresses, tokens, private keys and other personal data from screenshots and logs.

[Browse Just4IT projects](https://github.com/boby231981?tab=repositories) · [Optional donation via PayPal](https://paypal.me/boby231981)

Independent community projects. No affiliation with Synology. Software is provided as is, without warranty to the extent permitted by law.
