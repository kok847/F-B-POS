package com.example.pos.controller;

import com.example.pos.model.OrderEntity;
import com.example.pos.model.OrderItem;
import com.example.pos.model.Product;
import com.example.pos.service.POSService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api")
public class POSController {

    private final POSService posService;

    public POSController(POSService posService) {
        this.posService = posService;
    }

    @GetMapping("/products")
    public List<Product> listProducts() {
        return posService.listProducts();
    }

    @PostMapping("/products")
    public Product createProduct(@RequestBody Product p) {
        return posService.createProduct(p.getName(), p.getPriceCents(), p.getStock());
    }

    @PostMapping("/orders")
    public ResponseEntity<OrderEntity> createOrder(@RequestBody List<OrderItem> items, @RequestParam(required = false) String userId) {
        try {
            OrderEntity o = posService.createOrder(items, userId);
            return ResponseEntity.ok(o);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().build();
        }
    }

    @GetMapping("/recommendations")
    public List<Product> recommendations(@RequestParam String userId, @RequestParam(defaultValue = "5") int limit) {
        return posService.recommendForUser(userId, limit);
    }
}
