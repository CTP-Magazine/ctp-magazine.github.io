---
title: "OpenSSH gains support for ES384 FIDO keys"
date: 2026-12-06T14:00:58+00:00
publisher: "Undeadly"
feed: "Undeadly (OpenBSD Journal)"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://undeadly.org/cgi?action=article;sid=20261206140058"
site: "https://undeadly.org/cgi/"
teaser: "In another development in OpenSSH cryptography, Damien Miller (djm@ ) has just 2439 support for ES384 FIDO keys: CVSROOT: /cvs Module name: src Changes by: djm@cvs.openbsd.org 2026/12/05 17:46:51 Modified files: usr.bin/ssh: PROTOCOL.u2f authfd.c myproposal.h pathnames.h readconf.c sk-api.h …"
draft: false
---
<p class="synd-byline">From <a href="https://undeadly.org/cgi/">Undeadly</a> &middot; December 6, 2026 &middot; via Undeadly (OpenBSD Journal)</p>

<p>In another development in OpenSSH cryptography, Damien Miller (djm@ ) has just <a href="https://marc.info/?l=openbsd-cvs&amp;m=179651443950209&amp;w=2" target="_blank" rel="noopener">added</a> support for ES384 FIDO keys:</p>

<p>CVSROOT: /cvs Module name: src Changes by: <a href="mailto:djm@cvs.openbsd.org">djm@cvs.openbsd.org</a> 2026/12/05 17:46:51 Modified files: usr.bin/ssh: PROTOCOL.u2f authfd.c myproposal.h pathnames.h readconf.c sk-api.h sk-usbhid.c ssh-add.1 ssh-add.c ssh-ecdsa-sk.c ssh-keygen.1 ssh-keygen.c ssh-keyscan.1 ssh-keyscan.c ssh-sk.c ssh-sk.h ssh.1 ssh_config.5 sshd-auth.c sshd-session.c sshd.8 sshd.c sshd_config.5 sshkey.c sshkey.h Log message: Support for ES384 FIDO keys. Tested against Yubikey and (modified) OpenSK Feedback/ok tb@ markus@</p>

<p>The <a href="https://man.openbsd.org/ssh-keygen.1" target="_blank" rel="noopener">ssh-keygen(1)</a> type (<a href="https://man.openbsd.org/ssh-keygen.1#t" target="_blank" rel="noopener">-t</a>) is &quot;<a href="https://man.openbsd.org/ssh-keygen.1#ecdsa384-sk" target="_blank" rel="noopener">ecdsa384-sk</a>&quot;.</p>

<p>Damien <a href="https://hachyderm.io/@damienmiller/117736967476325976" target="_blank" rel="noopener">tooted</a> a little more information.</p>

<p>That&#x27;s great news for those hoping to wring some more useful life from existing FIDO authenticator hardware!</p>

<p class="synd-source">Originally published by <a href="https://undeadly.org/cgi/">Undeadly</a>. Read the full story at <a href="https://undeadly.org/cgi?action=article;sid=20261206140058">Undeadly</a>.</p>
