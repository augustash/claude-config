<?php

// Paste at the top of settings.php, after the @file docblock and before any
// include. See memory/drupal/pantheon-encoded-dot-php.md.

/**
 * PHP files asked for by name, and addresses that spell ".php" in code.
 *
 * Pantheon runs any PHP file in the docroot by its address, this one included,
 * so a request for it is answered as not found. It also runs index.php for
 * /index%2ephp/sale: Drupal takes /index%2ephp for the folder it lives in and
 * caches every link it builds with that in front, for all visitors. Those go
 * to the clean address; any other disguised .php is not found.
 *
 * Has to come first: nothing is loaded when this file is what was asked for.
 */
(static function () {
  $not_found = static function () {
    http_response_code(404);
    header('Cache-Control: public, max-age=3600');
    exit();
  };

  if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    $not_found();
  }

  [$path, $query] = explode('?', $_SERVER['REQUEST_URI'] ?? '', 2) + ['', NULL];
  $php = '#\.php(?=/|$)#i';
  if (preg_match_all($php, rawurldecode($path)) <= preg_match_all($php, $path)) {
    return;
  }

  [$first, $rest] = explode('/', ltrim($path, '/'), 2) + ['', ''];
  if (strtolower(rawurldecode($first)) !== 'index.php') {
    $not_found();
  }

  // One leading slash only: "//host" would send the visitor to another site.
  // 308 keeps a form post a post.
  $clean = '/' . ltrim($rest, '/\\') . ($query === NULL ? '' : '?' . $query);
  $is_read = in_array($_SERVER['REQUEST_METHOD'] ?? 'GET', ['GET', 'HEAD'], TRUE);
  header('Cache-Control: public, max-age=3600');
  header('Location: ' . $clean, TRUE, $is_read ? 301 : 308);
  exit();
})();
