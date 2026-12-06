# exit-ip

Check your current public IP exit info from the terminal — IP address,
geolocation and ISP — with zero dependencies.

Useful when you are connected through a VPN or proxy and want to verify
where your traffic actually exits before trusting it.

## Requirements

- Python 3.8+ (standard library only, nothing to install)

## Usage

```bash
# Your own exit IP, human-readable
python3 exit_ip.py

# Machine-readable JSON
python3 exit_ip.py --json

# Look up a specific IP address instead
python3 exit_ip.py --ip 8.8.8.8
```

Example output:

```
IP            203.0.113.10
Country       Japan
Country code  JP
Region        Osaka
City          Osaka
Timezone      Asia/Tokyo
ISP           Example ISP
Organization  Example Org
AS            AS0000 Example Network
```

## How it works

The script queries the free [ip-api.com](http://ip-api.com) JSON endpoint
for the caller's public IP (or the address passed with `--ip`) and prints
the fields that matter. No API key, no third-party packages.

## License

MIT — see [LICENSE](LICENSE).
