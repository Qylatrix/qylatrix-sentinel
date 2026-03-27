#!/usr/bin/env python3
import os
import time
import hashlib
import logging

class Sentinel:
      """Qylatrix Sentinel - Lightweight File Integrity and Anomaly Monitor"""

    def __init__(self, watch_dir="."):
              self.watch_dir = watch_dir
              self.hashes = {}
              logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(message)s')
              self.logger = logging.getLogger("Sentinel")

    def get_hash(self, filepath):
              hasher = hashlib.sha256()
              try:
                            with open(filepath, 'rb') as f:
                                              for chunk in iter(lambda: f.read(4096), b""):
                                                                    hasher.update(chunk)
                                                            return hasher.hexdigest()
                                      except: return None

          def scan(self):
                    self.logger.info(f"Scanning {self.watch_dir}...")
                    for root, dirs, files in os.walk(self.watch_dir):
                                  for file in files:
                                                    path = os.path.join(root, file)
                                                    h = self.get_hash(path)
                                                    if path in self.hashes:
                                                                          if self.hashes[path] != h:
                                                                                                    self.logger.warning(f"MODIFIED: {path}")
                                                                                                    self.hashes[path] = h
                                                    else:
                                                                          self.logger.info(f"NEW FILE: {path}")
                                                                          self.hashes[path] = h

                                        def run(self):
                                                  print("Qylatrix Sentinel Active. Monitoring for anomalies...")
                                                  while True:
                                                                self.scan()
                                                                time.sleep(10)

                                          if __name__ == "__main__":
                                                s = Sentinel()
                                                s.run()
