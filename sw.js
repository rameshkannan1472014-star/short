var CACHE_NAME='short-games-kaios-v1';
var FILES=['./games.html','./snake_mini_offline.html','./mini_block_builder_offline.html'];
self.addEventListener('install',function(event){
 event.waitUntil(caches.open(CACHE_NAME).then(function(cache){return cache.addAll(FILES);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(event){
 event.waitUntil(caches.keys().then(function(names){return Promise.all(names.map(function(name){if(name!==CACHE_NAME){return caches.delete(name);}}));}).then(function(){return self.clients.claim();}));
});
self.addEventListener('fetch',function(event){
 if(event.request.method!=='GET')return;
 event.respondWith(caches.match(event.request).then(function(cached){
  if(cached)return cached;
  return fetch(event.request).then(function(response){
   if(response&&response.status===200&&event.request.url.indexOf(self.location.origin)===0){
    var copy=response.clone();caches.open(CACHE_NAME).then(function(cache){cache.put(event.request,copy);});
   }
   return response;
  }).catch(function(){return caches.match('./games.html');});
 }));
});