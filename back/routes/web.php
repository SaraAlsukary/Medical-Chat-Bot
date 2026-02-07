<?php

use Illuminate\Support\Facades\Route;
use Illuminate\Support\Facades\View;
use App\Http\Controllers\UserController;


// return view
// Route::get('/hello',function(){
//     return 'hello silda and soad';
// });
Route::get('/', function () {
    return view('welcome');
});

// Route::view("/", "about");
// Route::get('/', function () {
//     return View::make('about');
// });

// // return string
// Route::get('/greeting', function () {
//     return 'Hello World';
// });
// using controller (the recomended way)

// Route::get('/user', [UserController::class, 'index']);
// Route::get('/user', UserController::class . 'index');
// old way
// Route::get('/user', 'UserController@index');
// Route::get('/user', [App\Http\Controllers\UserController::class, 'index']);
// php artisan route:list
// redirecte
// Route::redirect('/here', '/there');
// Route::get('/there',function(){

// return 'there';
// });

// METHODS IN ROUTE

// Route::get($uri, $callback);
// Route::post($uri, $callback);
// Route::put($uri, $callback);
// Route::patch($uri, $callback);
// Route::delete($uri, $callback);
// Route::options($uri, $callback);


// Route Parameters

// Route::get('/user/{id}', function (string $id) {
//     return 'User '.$id;
// });

// Route::get('/posts/{post}/comments/{comment}', function (string $postId, string $commentId) {
//     return 'Post '.$postId.' '.$commentId;

// });

// Route::get('/user/{name?}', function (?string $name = null) {
//     return $name;
// });

// Route::get('/user/{name?}', function (?string $name = 'John') {
//     return $name;
// });

// // Named Routes
Route::get('/user/profile', function () {
    return 'profile';
})->name('profile');


// passing data
// Array METHOD
// Route::get('/about', function () {
//     return view('about', ['name' => 'James']);
// });
// With METHOD

// Route::get('/about', function () {
//     return view('about')->with('name','sara')->with('age','23');
// });

// Compact METHOD

// Route::get('/about', function () {
//     $name = 'sara';
//     return view('about',compact('name'));
// });


// Directives

// Route::get('/home',function(){
// return view('pages.home');

// });
// Route::get('/login',function(){
// return view('pages.login');

// });
