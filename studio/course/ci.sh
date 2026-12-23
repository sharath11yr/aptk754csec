# Every install step has a time limit and four tries, so a machine that hangs can never cost an hour.   source ci.sh; try 150 <command ...>; apt <packages ...>
try() { local s=$1 t; shift; for t in 1 2 3 4; do timeout -k 5 "$s" "$@" && return 0; echo "::warning::try $t failed or took more than $s seconds: $*"; sleep $((t * 5)); done; return 1; }
apt() { try 180 sudo sh -c "apt-get -o DPkg::Lock::Timeout=60 update -qq && apt-get -o DPkg::Lock::Timeout=60 install -y -qq $* > /dev/null"; }
