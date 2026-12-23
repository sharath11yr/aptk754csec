# Every install step has a time limit and four tries, so a machine that hangs can never cost an hour.   source ci.sh; try 150 <command ...>; apt <packages ...>
try() { local s=$1 t; shift; for t in 1 2 3 4; do timeout -k 5 "$s" "$@" && return 0; echo "::warning::try $t failed or took more than $s seconds: $*"; sleep $((t * 5)); done; return 1; }
# the limit runs as root ("sudo timeout", not "timeout sudo"), otherwise a stuck installer survives, keeps the lock, and every retry fails too
apt() { local t; for t in 1 2 3 4; do
  sudo timeout -k 5 180 sh -c "dpkg --configure -a > /dev/null; apt-get -o DPkg::Lock::Timeout=60 -o Acquire::http::Timeout=20 -o Acquire::Retries=2 update -qq && DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=60 -o Acquire::http::Timeout=20 -o Acquire::Retries=2 install -y -qq $* > /dev/null" && return 0
  echo "::warning::install try $t failed or took more than 180 seconds: $*"; sleep $((t * 5)); done; return 1; }
